// Distribution of the maximum number of available triples with a common step.
// Each row lists n, F_3(n), then frequencies for Phi = 0,...,n-2 (or just 0).
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>

using Mask = std::uint64_t;
using Row = std::array<Mask, 64>;
static int index_of(Mask x) { return __builtin_ctzll(x); }

struct Search {
    Row link[64]{}, hist[64]{};
    int limit;

    explicit Search(int n) : limit(n) {
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < i; ++j)
                for (int a : {2*i-j, 2*j-i, (i+j)%2 ? -1 : (i+j)/2})
                    if (0 <= a && a < n) link[i][j] |= Mask(1) << a;
    }

    // One traversal for every length. A set with largest bit i is a subset
    // of every prefix from length i+1 onward. Restrict its availability mask.
    void visit(Mask x, Mask available, int first_length) {
        for (int n = first_length; n <= limit; ++n) {
            Mask o = available & ((Mask(1) << n) - 1);
            int peak = 0;
            for (int d = 1; 2*d + peak < n; ++d) {
                Mask starts = o & (o >> d) & (o >> (2*d));
                peak = std::max(peak, __builtin_popcountll(starts));
            }
            ++hist[n][peak];
        }
        Mask candidates = available & (~Mask(0) << first_length);
        while (candidates) {
            int i = index_of(candidates);
            Mask next = available;
            for (Mask t = x; t; t &= t-1) next &= ~link[i][index_of(t)];
            visit(x | (Mask(1) << i), next, i+1);
            candidates &= candidates-1;
        }
    }

    void run() {
        visit(0, (Mask(1) << limit) - 1, 0);
        for (int n = 1; n <= limit; ++n) {
            Mask total = 0;
            for (Mask count : hist[n]) total += count;
            std::cout << n << ' ' << total;
            for (int i = 0; i <= std::max(0, n-2); ++i) std::cout << ' ' << hist[n][i];
            std::cout << '\n';
        }
    }
};

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    int limit = std::stoi(argv[1]);
    if (limit < 1 || limit > 63) return 1;
    Search(limit).run();
}
