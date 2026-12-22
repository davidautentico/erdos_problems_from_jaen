// Exhaustive five-term AP search. Build with Clang or GCC, C++17 and -O3.
// Run with the even length (178, 180 or 182) and a positive worker count.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <thread>
#include <utility>
#include <vector>

using Word = unsigned __int128;
using Count = std::uint64_t;
using Location = std::pair<int, int>;
constexpr int max_half = 91;
constexpr int split = 14;
std::uint16_t gather[5][65536];

void require(bool ok) {
    if (!ok) {
        std::cerr << "Verification failed\n";
        std::abort();
    }
}

// For j=1..4, output bit d-1 is input bit j*d-1 for 1 <= d <= 16.
// The chunks have lengths 16, 16, 15, 16 respectively. For j=3,
// the final (sixteenth) sample is at bit 47.
inline unsigned sample(Word x, int j) {
    if (j == 1) return unsigned(x) & 65535;
    if (j == 2) return gather[2][x & 65535] | (gather[2][(x >> 16) & 65535] << 8);
    if (j == 3) return gather[3][x & 32767] | (gather[3][(x >> 15) & 32767] << 5)
                         | (gather[3][(x >> 30) & 32767] << 10)
                         | ((unsigned(x >> 47) & 1) << 15);
    return gather[4][x & 65535] | (gather[4][(x >> 16) & 65535] << 4)
           | (gather[4][(x >> 32) & 65535] << 8) | (gather[4][(x >> 48) & 65535] << 12);
}

void prepare() {
    for (int j = 1; j <= 4; ++j)
        for (int x = 0; x < 65536; ++x)
            for (int d = 1; j*d <= 16; ++d)
                gather[j][x] |= ((x >> (j*d-1)) & 1) << (d-1);
    for (int j = 1; j <= 4; ++j)
        for (int bit = 0; bit < max_half; ++bit) {
            unsigned expected = 0;
            for (int d = 1; d <= 16; ++d)
                if (bit == j*d-1) expected |= 1u << (d-1);
            require(sample(Word(1) << bit, j) == expected);
        }
}

struct Test {
    Word known, rest;
    int last;
    bool edge;
};
struct Condition {
    Word mask;
    int color, price;
};

struct Result {
    Count seeds[3]{}, leaves[3]{};
    std::map<Location, Count> counts;
    std::map<Location, std::string> examples;

    void example(Location loc, const std::string &word) {
        auto &old = examples[loc];
        if (old.empty() || word < old) old = word;
    }
    void merge(const Result &other) {
        for (int i : {0, 1, 2}) {
            seeds[i] += other.seeds[i];
            leaves[i] += other.leaves[i];
        }
        for (const auto &p : other.counts) counts[p.first] += p.second;
        for (const auto &p : other.examples) example(p.first, p.second);
    }
};

int direct(const std::string &w, Location &last) {
    int n = int(w.size()), hits = 0;
    for (int d = 1; d <= 44 && 4*d < n; ++d)
        for (int i = 0; i+4*d < n; ++i) {
            int j = 1;
            while (j <= 4 && w[i] == w[i+j*d]) ++j;
            if (j == 5) {
                last = {i+1, d};
                ++hits;
            }
        }
    return hits;
}

struct Search {
    int half, budget;
    int order[max_half], rank[max_half];
    std::vector<Test> tests;
    std::vector<Condition> needs[max_half];
    Result result;
    Word fixed;
    int fixed_hits;

    explicit Search(int n) : half(n/2), budget(n == 182 ? 4 : n-177) {
        // Odd positions of the full zero-based word, center out.
        for (int i = 0; i < half; ++i) {
            int p = (half-1)/2 + (i%2 ? (i+1)/2 : -i/2);
            order[i] = p;
            rank[p] = i;
        }
        for (int d = 1; 4*d < n; ++d)
            for (int i = 0; i+4*d < n; ++i) {
                Word bits[2]{};
                int last = -1;
                for (int j = i; j <= i+4*d; j += d) {
                    bits[j%2] |= Word(1) << (j/2);
                    if (j%2) last = std::max(last, rank[j/2]);
                }
                if (last >= 0 && d <= 44)
                    tests.push_back({bits[0], bits[1] ^ (Word(1) << order[last]), last, i == 0 || i+4*d == n-1});
            }
    }

    void leaf(Word other, int remaining) {
        require(remaining == 0);
        ++result.leaves[fixed_hits];
        std::string w;
        for (int i = 0; i < half; ++i) {
            w += char('0' + ((fixed >> i) & 1));
            w += char('0' + ((other >> i) & 1));
        }
        Location loc;
        require(direct(w, loc) == budget);
        if (half == 89) {
            // Recover all labelled words, including both colors, exactly once.
            // If d is odd the reflected case is already in this enumeration.
            for (int direction = 0; direction < (loc.second%2 ? 1 : 2); ++direction) {
                Location at = loc;
                std::string s = w;
                if (direction) {
                    std::reverse(s.begin(), s.end());
                    at.first = 179-loc.first-4*loc.second;
                }
                result.counts[at] += 2;
                result.example(at, s);
            }
        }
        // Both directions and both extension colors. Only use steps <=44.
        for (int side : {0, 1}) {
            int forbidden = 0;
            for (int d = 1; d <= 44 && forbidden != 3; ++d) {
                auto at = [&](int j) { return w[side ? 2*half-j*d : j*d-1]; };
                if (at(1) == at(2) && at(1) == at(3) && at(1) == at(4))
                    forbidden |= 1 << (at(1)-'0');
            }
            if (forbidden != 3) {
                std::cerr << "Extension " << side << " " << forbidden << " " << w << "\n";
                require(false);
            }
        }
    }

    template<int remaining>
    void complete(Word x, int pos) {
        if (pos == half) {
            leaf(x, remaining);
            return;
        }
        int cost[2]{};
        for (auto test : needs[pos]) {
            if ((x & test.mask) == (test.color ? test.mask : 0)) cost[test.color] += test.price;
            if (cost[0] > remaining && cost[1] > remaining) return;
        }
        for (int c : {0, 1}) {
            if (cost[c] > remaining) continue;
            Word y = x | (Word(c) << order[pos]);
            switch (remaining-cost[c]) {
                case 0: complete<0>(y, pos+1); break;
                case 1: complete<1>(y, pos+1); break;
                case 2: complete<2>(y, pos+1); break;
                case 3: complete<3>(y, pos+1); break;
                case 4: complete<4>(y, pos+1); break;
                default: require(false);
            }
        }
    }

    void fill(Word x, int used) {
        fixed = x;
        fixed_hits = used;
        ++result.seeds[used];
        for (int i = 0; i < half; ++i) needs[i].clear();
        for (auto t : tests) {
            Word ones = x & t.known;
            // At 182 the outside terms cannot occur in hits. With two hits
            // in the smaller class all four hits have even step.
            bool forbidden = half == 91 && (t.edge || (used == 2 && t.known));
            int price = forbidden ? 5 : 1;
            if (ones == 0) needs[t.last].push_back({t.rest, 0, price});
            if (ones == t.known) needs[t.last].push_back({t.rest, 1, price});
        }
        switch (budget-used) {
            case 1: complete<1>(0, 0); break;
            case 2: complete<2>(0, 0); break;
            case 3: complete<3>(0, 0); break;
            case 4: complete<4>(0, 0); break;
            default: require(false);
        }
    }

    template<int spare>
    void prefixes(Word x, int k) {
        if (k == half) {
            fill(x, budget/2-int(spare));
            return;
        }
        unsigned valid = ((1u << (k/4))-1) & 65535;
        unsigned a = sample(x, 1), b = sample(x, 2), c = sample(x, 3), d = sample(x, 4);
        unsigned one = a & b & c & d & valid;
        unsigned zero = ~(a | b | c | d) & valid;
        for (int h = 17; h <= k/4; ++h) {
            Word s = x >> (h-1), t = x >> (2*h-1), u = x >> (3*h-1), v = x >> (4*h-1);
            one  |= unsigned((s & t & u & v) & 1) << (h-1);
            zero |= unsigned(~(s | t | u | v) & 1) << (h-1);
        }
        if (half == 91 && k == 90) {
            if (!one) fill(2*x+1, 2-spare);
            if (!zero) fill(2*x, 2-spare);
            return;
        }
        if (!one) prefixes<spare>(2*x+1, k+1);
        else if constexpr (spare > 0) {
            if (!(one & (one-1))) prefixes<spare-1>(2*x+1, k+1);
            else if (spare == 2 && __builtin_popcount(one) == 2) prefixes<0>(2*x+1, k+1);
        }
        if (!zero) prefixes<spare>(2*x, k+1);
        else if constexpr (spare > 0) {
            if (!(zero & (zero-1))) prefixes<spare-1>(2*x, k+1);
            else if (spare == 2 && __builtin_popcount(zero) == 2) prefixes<0>(2*x, k+1);
        }
    }

    void job(unsigned x) {
        Location loc;
        std::string s;
        for (int i = split-1; i >= 0; --i) s += char('0'+((x >> i) & 1));
        int left = budget/2-direct(s, loc);
        if (left == 2) prefixes<2>(x, split);
        if (left == 1) prefixes<1>(x, split);
        if (left == 0) prefixes<0>(x, split);
    }
};

int main(int argc, char **argv) {
    require(argc == 3);
    int n = std::atoi(argv[1]), jobs = std::atoi(argv[2]);
    require((n == 178 || n == 180 || n == 182) && jobs >= 1 && jobs <= 64);
    prepare();
    std::atomic<unsigned> next{0};
    std::vector<Result> results(jobs);
    std::vector<std::thread> threads;
    for (int i = 0; i < jobs; ++i) threads.emplace_back([&, i] {
        Search search(n);
        for (;;) {
            unsigned x = next++;
            if (x >= 1u << (split-1)) break;  // top bit is fixed to zero
            if (n == 182 && x%128 == 0) std::cerr << "Job " << x << " of 8192\n";
            search.job(x);
        }
        results[i] = search.result;
    });
    for (auto &t : threads) t.join();
    Result total;
    for (auto &part : results) total.merge(part);
    for (int i = 0; i <= (n-177)/2; ++i)
        std::cout << "Fixed hits " << i << " seeds " << total.seeds[i]
                  << " leaves " << total.leaves[i] << '\n';
    for (const auto &[loc, count] : total.counts)
        std::cout << loc.first << ' ' << loc.second << ' ' << count << ' '
                  << total.examples.at(loc) << '\n';
    if (n == 182) std::cout << "Verified 182 and both one-point extensions using the bound for 181\n";
    else std::cout << "Verified " << n << " and both one-point extensions\n";
}
