// Odysseus F01-E2/1.0, ki:gpt. Rechenkern zum oeffentlichen Pruefplan, Abschnitte 2-4.
// Aufruf: kern.exe A|B|C|D|E|F|G Y-Datei. Der Aufrufer bildet X und zieht r.
// stdin (Little Endian): n,q (u32), q Codes (Laenge u32 + UTF-8), je Rechnung
// Anzahl u32 und die strikt aufsteigenden u32-Indizes. C-G: q x u64 fuer r.
// D: zusaetzlich ein u64-Modul aus der beim Aufrufer festgelegten Liste.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iostream>
#include <streambuf>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace {
using u32 = std::uint32_t;
using u64 = std::uint64_t;
using u128 = __uint128_t;
using std::size_t;
static_assert(sizeof(size_t) >= 8, "64-bit host required");
constexpr u64 TWO61 = u64{1} << 61;
constexpr u32 LIMIT = u32{1} << 20;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

void read_bytes(std::istream& in, void* dst, size_t n) {
    if (n) {
        in.read(static_cast<char*>(dst), static_cast<std::streamsize>(n));
        require(bool(in), "Eingabe unvollstaendig oder Lesefehler");
    }
}

template<typename T> T scalar(std::istream& in) {
    T value;
    read_bytes(in, &value, sizeof(value));
    return value;
}

struct Input {
    size_t n, q;
    std::vector<std::string> labels;
    std::vector<std::vector<u32>> baskets;
    std::vector<u32> diag;
    std::vector<u64> r;
    u64 modulus = 0;
};

Input read_input(std::istream& in, char method) {
    Input x;
    x.n = scalar<u32>(in);
    x.q = scalar<u32>(in);
    require(x.n > 0 && x.n < LIMIT && x.q >= 4 && x.q < LIMIT, "X ausserhalb des Plans");
    x.labels.reserve(x.q);
    for (size_t j = 0; j < x.q; ++j) {
        const u32 len = scalar<u32>(in);
        // Ein Code stammt aus einer einzelnen Excel-Zelle, nicht aus Y.
        require(len && len <= 4 * 32767, "Ungueltige Codelaenge in X");
        std::string code(len, '\0');
        read_bytes(in, code.data(), len);
        require(x.labels.empty() || code > x.labels.back(), "Codes in X nicht streng sortiert");
        x.labels.push_back(std::move(code));
    }
    x.diag.assign(x.q, 0);
    x.baskets.resize(x.n);
    for (auto& basket : x.baskets) {
        const u32 count = scalar<u32>(in);
        require(count && count <= x.q, "Ungueltige Rechnungsgroesse");
        basket.resize(count);
        read_bytes(in, basket.data(), count * sizeof(u32));
        for (u32 k = 0; k < count; ++k) {
            u32 j = basket[k];
            require(j < x.q && (!k || basket[k - 1] < j), "Ungueltige Artikelindizes");
            ++x.diag[j];
        }
    }
    for (u32 count : x.diag) require(count > 0, "Artikel ohne Rechnung in X");
    if (method >= 'C') {
        x.r.resize(x.q);
        read_bytes(in, x.r.data(), x.q * sizeof(u64));
        for (u64 v : x.r) require(v < (u64{1} << 40), "r ausserhalb des Plans");
    }
    if (method == 'D') {
        x.modulus = scalar<u64>(in);
        require((u64{1} << 60) < x.modulus && x.modulus < TWO61 - 1, "D-Modul ausserhalb des Plans");
    }
    require(in.peek() == std::char_traits<char>::eof() && !in.bad(), "Enddaten oder Lesefehler bei X");
    return x;
}

// Erst Dateigroesse und Kopf gegen X abgleichen. Kein Wert aus Y bestimmt
// eine Speicherreservierung. Weder Abkuerzung noch Ueberlauf beim Einlesen.
bool read_y(const char* path, const Input& x, std::vector<u32>& y) {
    std::ifstream in(path, std::ios::binary | std::ios::ate);
    require(bool(in), "Y nicht lesbar");
    u64 expected = 8 + x.q * x.q * sizeof(u64);
    for (const auto& code : x.labels) expected += sizeof(u32) + code.size();
    const std::streamoff actual = in.tellg();
    require(actual >= 0, "Y-Dateigroesse nicht ermittelbar");
    if (static_cast<u64>(actual) != expected) return false;
    in.seekg(0);
    char magic[4];
    read_bytes(in, magic, 4);
    if (std::memcmp(magic, "ODY1", 4) || scalar<u32>(in) != x.q) return false;
    std::string tmp;
    for (const auto& code : x.labels) {
        if (scalar<u32>(in) != code.size()) return false;
        tmp.resize(code.size());
        read_bytes(in, tmp.data(), tmp.size());
        if (tmp != code) return false;
    }
    const size_t q = x.q;
    y.resize(q * q);
    std::vector<u64> row(q);
    for (size_t i = 0; i < q; ++i) {
        read_bytes(in, row.data(), q * sizeof(u64));
        if (row[i] != x.diag[i]) return false;
        for (size_t j = 0; j < q; ++j) {
            if (row[j] > x.n || row[j] > std::min(x.diag[i], x.diag[j])) return false;
            y[i * q + j] = static_cast<u32>(row[j]);
        }
    }
    if (in.peek() != std::char_traits<char>::eof()) return false;
    require(!in.bad(), "Lesefehler am Dateiende");
    // Blockweise Symmetriepruefung, identisch fuer A-G.
    constexpr size_t block = 32;
    for (size_t a = 0; a < q; a += block)
        for (size_t b = a; b < q; b += block)
            for (size_t i = a; i < std::min(a + block, q); ++i)
                for (size_t j = std::max(i + 1, b); j < std::min(b + block, q); ++j)
                    if (y[i * q + j] != y[j * q + i]) return false;
    return true;
}

bool direct(const Input& x, const std::vector<u32>& y) {
    const size_t q = x.q;
    std::vector<u32> upper(q * (q + 1) / 2);
    std::vector<size_t> shift(q);
    for (size_t i = 0; i < q; ++i) shift[i] = i * q - i * (i + 1) / 2;
    for (const auto& basket : x.baskets) {
        for (size_t k = 0; k < basket.size(); ++k) {
            const size_t i = basket[k];
            u32* row = upper.data() + shift[i];
            const u32* target = y.data() + i * q;
            for (size_t l = k; l < basket.size(); ++l) {
                u32 j = basket[l];
                if (++row[j] > target[j]) return false;
            }
        }
    }
    for (size_t i = 0; i < q; ++i)
        for (size_t j = i; j < q; ++j)
            if (upper[shift[i] + j] != y[i * q + j]) return false;
    return true;
}

bool bitsets(const Input& x, const std::vector<u32>& y) {
    const size_t words = (x.n + 63) / 64;
    std::vector<u64> bits(x.q * words);
    std::vector<std::vector<u32>> occupied(x.q);
    for (size_t b = 0; b < x.n; ++b) {
        const u32 w = static_cast<u32>(b / 64);
        const u64 mask = u64{1} << (b % 64);
        for (u32 j : x.baskets[b]) {
            u64& value = bits[j * words + w];
            if (!value) occupied[j].push_back(w);
            value |= mask;
        }
    }
    for (size_t i = 0; i < x.q; ++i) {
        const u64* a = bits.data() + i * words;
        for (size_t j = i; j < x.q; ++j) {
            const u64* b = bits.data() + j * words;
            const auto& ids = occupied[i].size() < occupied[j].size() ? occupied[i] : occupied[j];
            u32 count = 0;
            if (2 * ids.size() < words) {
                for (u32 w : ids) count += __builtin_popcountll(a[w] & b[w]);
            } else {
                for (size_t w = 0; w < words; ++w) count += __builtin_popcountll(a[w] & b[w]);
            }
            if (count != y[i * x.q + j]) return false;
        }
    }
    return true;
}

// Fuer F/G: z < 2^80, m = 2^61-c. Ein Falten ergibt < m + 5*2^19,
// daher reicht hoechstens eine Subtraktion. Alle Operationen vorzeichenlos.
template<u64 c> constexpr u64 folded(u128 z) {
    constexpr u64 m = TWO61 - c;
    u64 t = (static_cast<u64>(z) & (TWO61 - 1)) + static_cast<u64>(z >> 61) * c;
    return (t >= m) ? t - m : t;
}

template<u64 c> constexpr bool check_fold() {
    constexpr u128 m = TWO61 - c;
    for (u128 z : {u128{0}, m - 1, m, m + 1, m * 2, (u128{1} << 80) - 1})
        if (folded<c>(z) != z % m) return false;
    return true;
}
static_assert(check_fold<1>() && check_fold<5>());

template<char method> bool project(const Input& x, const std::vector<u32>& y) {
    // Jede Summe < n*q*2^40 < 2^80. C,D,F,G koennen bis zum
    // Zeilenende exakt akkumulieren. E rechnet modulo 2^64.
    using Sum = std::conditional_t<method == 'E', u64, u128>;
    std::vector<Sum> rhs(x.q);
    for (const auto& basket : x.baskets) {
        u64 s = 0;  // Xr bleibt unter 2^60.
        for (u32 j : basket) s += x.r[j];
        for (u32 j : basket) rhs[j] += s;
    }
    bool ok = true;
    for (size_t i = 0; i < x.q; ++i) {
        Sum lhs = 0;
        const u32* row = y.data() + i * x.q;
        for (size_t j = 0; j < x.q; ++j)
            lhs += static_cast<u64>(row[j]) * x.r[j];  // einzelnes Produkt < 2^60
        if constexpr (method == 'D') ok &= lhs % x.modulus == rhs[i] % x.modulus;
        else if constexpr (method == 'F') ok &= folded<1>(lhs) == folded<1>(rhs[i]);
        else if constexpr (method == 'G') ok &= folded<5>(lhs) == folded<5>(rhs[i]);
        else ok &= lhs == rhs[i];
    }
    return ok;
}

// Der DLL-Aufrufer behaelt den unveraenderten binaeren Puffer bis zur Rueckkehr.
// Die gemeinsame Leselogik benoetigt nur read() und peek().
class Buffer final : public std::streambuf {
    const char* pos;
    size_t left;
public:
    Buffer(const char* ptr, size_t count) : pos(ptr), left(count) {}
protected:
    std::streamsize xsgetn(char* out, std::streamsize count) override {
        if (count <= 0) return 0;
        const size_t n = std::min(static_cast<size_t>(count), left);
        if (n) {
            std::memcpy(out, pos, n);
            pos += n;
            left -= n;
        }
        return static_cast<std::streamsize>(n);
    }
    int_type underflow() override {
        return left ? traits_type::to_int_type(*pos) : traits_type::eof();
    }
};

int verify(char method, const char* path, std::istream& in) {
    const u32 one = 1;
    require(*reinterpret_cast<const unsigned char*>(&one) == 1, "Little Endian erforderlich");
    require(method >= 'A' && method <= 'G' && path && *path, "Ungueltige Argumente");
    auto x = read_input(in, method);
    std::vector<u32> y;
    if (!read_y(path, x, y)) return 2;
    bool ok;
    switch (method) {
    case 'A': ok = direct(x, y); break;
    case 'B': ok = bitsets(x, y); break;
    case 'C': ok = project<'C'>(x, y); break;
    case 'D': ok = project<'D'>(x, y); break;
    case 'E': ok = project<'E'>(x, y); break;
    case 'F': ok = project<'F'>(x, y); break;
    case 'G': ok = project<'G'>(x, y); break;
    default: throw std::runtime_error("Unbekannte Variante");
    }
    return ok ? 0 : 1;
}
}  // namespace

// ctypes.CDLL: 0 = ANNEHMEN, 1 = ABLEHNEN nach Test, 2 = ABLEHNEN vor Test,
// -1 = ABBRUCH (technisch). Der Dateipfad ist nullterminiert, der Puffer nicht.
extern "C"
#ifdef _WIN32
__declspec(dllexport)
#endif
int pruefe(char method, const char* ascii_path, const char* binary_input, size_t byte_count) noexcept {
    if (!binary_input || !byte_count) return -1;
    try {
        Buffer view(binary_input, byte_count);
        std::istream in(&view);
        return verify(method, ascii_path, in);
    } catch (...) {
        return -1;
    }
}

int main(int argc, char** argv) {
    try {
        require(argc == 3 && std::strlen(argv[1]) == 1 && argv[1][0] >= 'A' && argv[1][0] <= 'G',
                "Erwartet: kern A|B|C|D|E|F|G Y-Datei");
#ifdef _WIN32
        require(_setmode(_fileno(stdin), _O_BINARY) != -1, "Binaereingabe nicht verfuegbar");
#endif
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        std::cout << (verify(argv[1][0], argv[2], std::cin) == 0 ? "ANNEHMEN\n" : "ABLEHNEN\n");
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "ABBRUCH: " << e.what() << '\n';
        return 2;
    }
}
