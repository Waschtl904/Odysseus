// F01-E2/1.0, ki:gpt. Unabhaengige, exakte Kontrolle der Konstanten F und D.
// Eingabe: Ausgabe von python -B primliste.py. Es werden nur die 829 ganzen
// Zahlen im fixierten Intervall von D[15] bis F einschliesslich untersucht.
#include <array>
#include <cstdint>
#include <iostream>

using Zahl = std::uint64_t;
constexpr Zahl F = (Zahl{1} << 61) - 1;
constexpr Zahl unten = 2305843009213693123ULL;
static_assert(unten > (Zahl{1} << 60) && unten < F);
static_assert(F - unten + 1 == 829);

// Bei Zusammengesetztheit existiert ein Primteiler bis einschliesslich
// sqrt(n). Ausser 2,3,5 liegen alle solchen Primteiler in den acht Klassen
// modulo 30. Das Produkt d*d bleibt hier stets kleiner als 2^62.
static bool prim(Zahl n) {
    if (n % 2 == 0 || n % 3 == 0 || n % 5 == 0) return false;
    constexpr Zahl rest[] = {1, 7, 11, 13, 17, 19, 23, 29};
    for (Zahl basis = 0; ; basis += 30) {
        for (Zahl r : rest) {
            const Zahl d = basis + r;
            if (d == 1) continue;
            if (d*d > n) return true;
            if (n % d == 0) return false;
        }
    }
}

int main() {
    std::array<Zahl, 17> erwartet{};
    for (Zahl &x : erwartet) {
        if (!(std::cin >> x)) {
            std::cerr << "Erwartet werden F und die 16 Werte aus D.\n";
            return 2;
        }
    }
    std::cin >> std::ws;
    if (!std::cin.eof() || erwartet.front() != F || erwartet.back() != unten) {
        std::cerr << "Intervall oder Umfang der Eingabe weicht ab.\n";
        return 2;
    }
    unsigned gefunden = 0;
    for (Zahl n = F; n >= unten; --n) {
        if (!prim(n)) continue;
        if (gefunden == erwartet.size() || erwartet[gefunden] != n) {
            std::cerr << "Abweichung bei Position " << gefunden << ": " << n << '\n';
            return 1;
        }
        ++gefunden;
    }
    if (gefunden != erwartet.size()) {
        std::cerr << "Abweichende Anzahl echter Primzahlen.\n";
        return 1;
    }
    std::cout << "OK: " << F - unten + 1 << " ganze Zahlen lueckenlos geprueft. "
              << gefunden << " Primzahlen, F und D in exakter Reihenfolge.\n";
    return 0;
}
