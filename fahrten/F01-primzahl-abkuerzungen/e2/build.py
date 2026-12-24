"""F01-E2/1.0. Nur Übersetzung und Erfassung der Umgebung, keine Zeitprobe."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess as sp
import sys
import xml.parsers.expat as expat
import zlib

ROOT = Path(__file__).resolve().parent
FLAGS = ["-std=c++17", "-O3", "-march=native", "-DNDEBUG", "-static",
         "-Wl,--no-insert-timestamp", "-frandom-seed=OdysseusF01", "-s"]
DLL = ["-shared", "-Wl,--image-base,0x68a00000"]
QUELLEN = ["referenz.py", "pruefer.py", "leser.py", "kern.cpp", "lauf.py",
           "auswertung.py", "primliste.py", "pruefe_primliste.cpp", "build.py"]


def sha(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def versionsdaten():
    import winreg
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                        r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
        cpu = winreg.QueryValueEx(k, "ProcessorNameString")[0].strip()
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                        r"SOFTWARE\Microsoft\Windows NT\CurrentVersion") as k:
        os_info = {key: winreg.QueryValueEx(k, key)[0] for key in
                   ["DisplayVersion", "CurrentBuild", "UBR", "EditionID"]}
    return dict(cpu=cpu, logische_prozessoren=os.cpu_count(), windows=os_info,
                python=sys.version, python_exe_sha256=sha(sys.executable),
                python_dll_sha256=sha(Path(sys.base_prefix) / "python313.dll"),
                sqlite=sqlite3.sqlite_version, expat=expat.EXPAT_VERSION,
                zlib=zlib.ZLIB_RUNTIME_VERSION, extern="keine Python-Drittpakete")


def werkzeuge():
    def version(*args):
        return sp.check_output(args, text=True).splitlines()[0]
    return dict(compiler=version("g++", "--version"), ziel=version("g++", "-dumpmachine"),
                linker=version("ld", "--version"), flags=FLAGS, dll_flags=DLL,
                compiler_sha256=sha(shutil.which("g++")), linker_sha256=sha(shutil.which("ld")))


def zustand():
    return dict(system=versionsdaten(), werkzeuge=werkzeuge(),
                sha256={s: sha(ROOT / s) for s in QUELLEN + ["kern.dll"]})


if __name__ == "__main__":
    if sys.platform != "win32" or sys.maxsize < 2**63 - 1:
        raise SystemExit("Vorgesehen für Windows x64")
    for quelle, ziel, zusatz in [("kern.cpp", "kern.dll", DLL), ("kern.cpp", "kern.exe", []),
                                ("pruefe_primliste.cpp", "pruefe_primliste.exe", [])]:
        sp.run(["g++", *FLAGS, *zusatz, quelle, "-o", ziel], cwd=ROOT, check=True)
    print(json.dumps(zustand(), ensure_ascii=True, indent=2))
