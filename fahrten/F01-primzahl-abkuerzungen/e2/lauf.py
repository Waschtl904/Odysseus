"""Odysseus F01-E2/1.0, ki:gpt. Ohne explizite Freigabe kein Messlauf."""
import argparse
from contextlib import ExitStack, contextmanager
import ctypes as ct
import hashlib
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import time

import auswertung
from build import ROOT, sha, zustand
from primliste import D, F
import referenz

VERSUCH = "F01-E2/1.0"
REPO = ROOT.parents[2]
MANIFEST = ROOT / "manifest.json"
FAELLE = ("K0", "K1", "K2", "K3", "K4", "K5a", "K5b", "K5c")
STATISTIK = ("n", "q", "zeilen", "ausgeschlossen", "eindeutige_paare", "duplikate")
ENERGIE = "GRENZE: keine registrierte Energiequelle"


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def schreiben(p, obj):
    with p.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.write("\n")


def protokoll(p, zeile):
    with p.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(zeile, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def plan():
    reihe = "ABCDEFG"
    for fall in FAELLE:
        for i, v in enumerate(reihe, 1):
            yield "funktion", fall, 0, i, v
    yield "komponente", "K6", 0, 0, "-"
    rotationen = [reihe[j:] + reihe[:j] for j in range(len(reihe))]
    for b, folge in enumerate(rotationen + [r[::-1] for r in rotationen], 1):
        for i, v in enumerate(folge, 1):
            yield "haupt", "K0", b, i, v
    for b, folge in enumerate(rotationen[:3], 1):
        for i, v in enumerate(folge, 1):
            yield "diagnose", f"K{b}", b, i, v


def k6():
    e, g = 1 << 64, F - 4
    details = []
    for delta, soll in [(e, {"E"}), (F*e, {"E", "F"}), (g*e, {"E", "G"})]:
        # Python-Ganzzahlen. Der direkte Restvergleich hat weder r noch ODY1.
        moduli = {**{f"D{i}": m for i, m in enumerate(D)}, "E": e, "F": F, "G": g}
        blind = [k for k, m in moduli.items() if (1 + delta) % m == 1 % m]
        fordere(1 + delta != 1 and set(blind) == soll, "K6")
        details.append(dict(delta=str(delta), uebersehen=blind))
    return details


def pinnen():
    kernel = ct.windll.kernel32
    h = ct.c_void_p(-1)
    fordere(kernel.SetProcessAffinityMask(h, ct.c_size_t(1)), "CPU 0 nicht verfügbar")
    aktuell, system = ct.c_size_t(), ct.c_size_t()
    fordere(kernel.GetProcessAffinityMask(h, ct.byref(aktuell), ct.byref(system))
            and aktuell.value == 1, "Affinität")


@contextmanager
def sperre(p):
    # FILE_SHARE_READ ohne FILE_SHARE_WRITE/DELETE für die ganze Verwendung.
    kernel = ct.windll.kernel32
    create = kernel.CreateFileW
    create.restype = ct.c_void_p
    create.argtypes = [ct.c_wchar_p, ct.c_uint32, ct.c_uint32, ct.c_void_p,
                       ct.c_uint32, ct.c_uint32, ct.c_void_p]
    handle = create(str(p), 0x80000000, 1, None, 3, 0x80, None)
    if handle == ct.c_void_p(-1).value:
        raise OSError("Lesesperre fehlgeschlagen: " + p.name)
    try:
        yield
    finally:
        kernel.CloseHandle(ct.c_void_p(handle))


def cpu_ns(proc):
    start, ende, kern, user = (ct.c_uint64() for _ in range(4))
    if ct.windll.kernel32.GetProcessTimes(ct.c_void_p(int(proc._handle)),
                                          ct.byref(start), ct.byref(ende),
                                          ct.byref(kern), ct.byref(user)):
        return 100 * (kern.value + user.value)
    return None


def warm(p):
    with p.open("rb") as f:
        while f.read(1024 * 1024):
            pass


def kontrolliere(m_hash, siegel):
    fordere(sys.platform == "win32" and sys.flags.no_site and sys.dont_write_bytecode,
            "Windows x64, python -B -S erforderlich")
    fordere(sha(MANIFEST) == m_hash, "Manifest-Hash")
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    fordere(m["versuch"] == VERSUCH and m["build"] == zustand(), "Build oder System")
    fordere(m["D"] == D and m["F"] == F and m["G"] == F-4, "Modulliste")
    fordere(m["plan_sha256"] == sha(ROOT.parent / "F01-E2-Pruefplan.md"), "Prüfplan")
    public = REPO / "siegel" / (m["siegel"] + ".json")
    s = json.loads(public.read_text(encoding="utf-8"))
    fordere(s["fingerabdruck"] == siegel and s["id"] == m["siegel"] and
            s["agent"] == "ki:gpt" and s["fahrt"] == "F01" and
            not public.with_suffix(".aufgedeckt.md").exists(), "Siegel")
    for name in ("logbuch", "siegel"):
        sp.run([sys.executable, "-B", "-S", f"werkzeuge/{name}.py", "pruefen"],
               cwd=REPO, check=True)
    sp.run(["git", "merge-base", "--is-ancestor", m["programm_commit"], "HEAD"],
           cwd=REPO, check=True)
    for p in (public, MANIFEST):
        rel = p.relative_to(REPO).as_posix()
        fordere(sp.check_output(["git", "show", "HEAD:" + rel], cwd=REPO)
                == p.read_bytes(), "Fehlende oder geänderte Registrierung")
    for name, digest in m["build"]["sha256"].items():
        if name != "kern.dll":
            rel = (ROOT / name).relative_to(REPO).as_posix()
            blob = sp.check_output(["git", "show", m["programm_commit"] + ":" + rel], cwd=REPO)
            fordere(hashlib.sha256(blob).hexdigest() == digest, "Git-Abgleich " + name)
    return m


def aufruf(z, xlsx, ordner, stats):
    v = z["variante"]
    pfad = z["zufallsprotokoll"]
    log = str(ordner / pfad) if pfad else "-"
    cmd = [sys.executable, "-B", "-S", str(ROOT / "pruefer.py"), v, str(xlsx),
           z["fall"] + ".bin", log]
    env = dict(os.environ, ODY_F01_ABLAUF=VERSUCH, PYTHONUTF8="1", PYTHONPATH="")
    start = time.perf_counter_ns()
    with sp.Popen(cmd, cwd=ordner / "y", stdout=sp.PIPE, stderr=sp.PIPE,
                  stdin=sp.DEVNULL, env=env) as proc:
        out, err = proc.communicate()
        z["zeit_ns"] = time.perf_counter_ns() - start
        z["exitcode"] = proc.returncode
        z["cpu_ns"] = cpu_ns(proc)
    if err or z["exitcode"] != 0:
        z["stdout"] = out.decode("utf-8", "replace")
        raise RuntimeError(err.decode("utf-8", "replace") or "Prüfer abgebrochen")
    result = json.loads(out)
    z.update(ist=result["ist"], runden=result["runden"],
             peak_bytes=result["peak_bytes"], statistik=result["statistik"])
    if pfad:
        p = ordner / pfad
        fordere(p.stat().st_size == 5 * stats["q"] + int(v == "D"), "Zufallslänge")
        z["zufall_sha256"] = sha(p)
    fordere(result["statistik"] == stats, "Leser weichen voneinander ab")
    fordere(z["ist"] == z["soll"], "Falsches Urteil oder Zufallskollision")
    erwartet = int(v not in "AB" and z["fall"] in ("K0", "K1", "K2", "K3"))
    fordere(z["runden"] == erwartet, "Unerwarteter Abbruch der Prüfung")


def serie(xlsx, ordner, m, m_hash, siegel):
    pinnen()
    y, roh = ordner / "y", ordner / "roh.jsonl"
    y.mkdir()
    (ordner / "zufall").mkdir()
    with ExitStack() as locks:
        for p in [xlsx, MANIFEST, *(ROOT / name for name in m["build"]["sha256"])]:
            locks.enter_context(sperre(p))
        original = sha(xlsx)
        fordere(original == m["daten"]["xlsx_sha256"], "UCI-Arbeitsmappe weicht ab")
        fordere(sha(MANIFEST) == m_hash and m["build"] == zustand(), "Geänderter Stand")
        info = referenz.erzeuge(xlsx, y)
        stats = {k: info[k] for k in STATISTIK}
        hashes, eingaben = {}, {}
        for fall in FAELLE:
            p = y / (fall + ".bin")
            locks.enter_context(sperre(p))
            hashes[fall] = sha(p)
            eingaben[fall] = hashlib.sha256(bytes.fromhex(original + hashes[fall])).hexdigest()
        schreiben(ordner / "fixierung.json", dict(versuch=VERSUCH, manifest_sha256=m_hash,
                  siegel=siegel, xlsx_sha256=original, y_sha256=hashes,
                  eingabe_sha256=eingaben, referenz=info))
        for nr, (phase, fall, b, pos, v) in enumerate(plan(), 1):
            if phase == "haupt" and pos == 1:
                warm(xlsx)
                warm(y / "K0.bin")
            z = dict(versuch=VERSUCH, build_sha256=m_hash, phase=phase, fall=fall,
                     block=b, position=pos, variante=v, ist="ABBRUCH", exitcode=None,
                     abweichung=None)
            try:
                if fall == "K6":
                    z.update(soll="BESTANDEN")
                    z.update(details=k6(), ist="BESTANDEN", exitcode=0)
                else:
                    z.update(eingabe_sha256=eingaben[fall], soll=info["soll"][fall],
                             zeit_ns=None, cpu_ns=None, peak_bytes=None, runden=0,
                             energie_fehler=ENERGIE, joule=None, domaene=None,
                             zufallsprotokoll=None if v in "AB" else f"zufall/{nr:03d}.bin")
                    aufruf(z, xlsx, ordner, stats)
            except BaseException as exc:
                z["abweichung"] = repr(exc)
                raise
            finally:
                protokoll(roh, z)
        fordere(sha(xlsx) == original and all(sha(y / (k + ".bin")) == h
                for k, h in hashes.items()), "Geänderte Eingaben")
        fordere(m["build"] == zustand() and sha(MANIFEST) == m_hash, "Softwarewechsel")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--siegel", required=True, help="öffentlicher Fingerabdruck")
    parser.add_argument("--messen", action="store_true", help="nur nach Freigabe des Mentors")
    parser.add_argument("--xlsx", type=Path)
    parser.add_argument("--ziel", type=Path)
    a = parser.parse_args()
    m = kontrolliere(a.manifest_sha256, a.siegel)
    if not a.messen:
        print("Registrierung lokal abgeglichen. Keine Zeitprobe.")
        return
    fordere(a.xlsx and a.ziel and a.xlsx.is_file(), "Eingabe oder Ziel fehlt")
    xlsx, ziel = a.xlsx.resolve(), a.ziel.resolve()
    fordere(not ziel.is_relative_to(REPO) and not xlsx.is_relative_to(REPO),
            "Eingabe und Ergebnis außerhalb des Repos aufbewahren")
    ziel.mkdir(exist_ok=False)
    try:
        serie(xlsx, ziel, m, a.manifest_sha256, a.siegel)
        bericht = auswertung.auswerten(auswertung.lesen(ziel / "roh.jsonl"))
        fordere(not bericht["fehler"], str(bericht["fehler"]))
        schreiben(ziel / "bericht.json", bericht)
    except BaseException as exc:
        protokoll(ziel / "roh.jsonl", dict(versuch=VERSUCH, abweichung=repr(exc),
                                            sperre="GRENZE"))
        schreiben(ziel / "GRENZE.json", dict(grund=repr(exc)))
        raise


if __name__ == "__main__":
    main()
