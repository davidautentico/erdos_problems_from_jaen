// C++20. Use affine permutations and global color reversal to visit
// one representative per orbit. Independent check using equation (6).
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using Mask = std::uint32_t;
using Count = std::int64_t;

void sweep(int h) {
    const Mask population = Mask{1} << h, full = population - 1;
    std::vector<bool> visited(population);
    const int stride = h*h+h;
    std::vector<Count> counts((h+1)*h*stride), moments(counts.size());
    const auto index = [=](int m, int r, int value) {
        return (m*h+r)*stride + value;
    };
    Count covered = 0, orbits = 0;
    for (Mask word = 0; word < population; ++word) {
        if (visited[word]) continue;
        const int sum = 2 * std::popcount(word) - h;
        int low[30] = {}, high[30] = {};
        std::fill_n(low, h, h);
        std::fill_n(high, h, -h);
        int size = 0;
        for (int step = 1; step < h; ++step) {
            Mask bits = 0;
            for (int i = 0; i < h; ++i)
                bits |= ((word >> ((step * i) % h)) & 1u) << i;
            for (int rotation = 0; rotation < h; ++rotation) {
                if (!visited[bits]) {
                    size += 2;
                    visited[bits] = visited[full ^ bits] = true;
                }
                int prefix = 0;
                for (int r = 0; r < h; ++r) {
                    low[r] = std::min(low[r], prefix);
                    high[r] = std::max(high[r], prefix);
                    prefix += 2 * int((bits >> r) & 1u) - 1;
                }
                bits = ((bits << 1) & full) | (bits >> (h-1));
            }
        }
        // Both the two-sided maximum and the squared sum are invariant.
        for (int m = 1; m <= h; ++m)
            for (int r = 0; r < h; ++r) {
                int value = std::max(std::abs(m*sum + low[r]), std::abs(m*sum + high[r]));
                counts[index(m,r,value)] += size;
                moments[index(m,r,value)] += Count(sum*sum - h) * size;
            }
        covered += size;
        ++orbits;
    }
    if (covered != population) throw std::logic_error("incomplete orbit partition");

    Count best_num = 2, best_den = 1;
    int tests = 0, small_tests = 0, best_k = 0, best_cut = 0;
    for (int m = 1; m <= h; ++m)
        for (int r = 0; r < h; ++r) {
            int k = m*h+r;
            if (k == h) continue;
            Count failed = 0, moment = 0;
            for (int value = k; value >= 2; value -= 2) {
                failed += counts[index(m,r,value)];
                moment += moments[index(m,r,value)];
                int cut = value - 2;
                if (failed == population) continue;
                if (!failed || moment <= 0 || moment % (h*(h-1)) != 0)
                    throw std::logic_error("bad coefficient");
                ++tests;
                small_tests += m <= 3 && cut <= k/2;
                // After division both factors are at most 2^29, so products fit.
                Count num = moment/(h*(h-1));
                if (num * best_den < best_num * failed) {
                    best_num = num;
                    best_den = failed;
                    best_k = k;
                    best_cut = cut;
                }
            }
        }
    auto g = std::gcd(best_num, best_den);
    std::cout << h << ' ' << orbits << ' ' << tests << ' ' << small_tests << ' ' << best_num/g
              << '/' << best_den/g << ' ' << best_k << ' ' << best_cut << std::endl;
}

int main() {
    std::cout << "h orbits tests small_tests min_c/a k cut\n";
    for (int h : {3, 5, 7, 11, 13, 17, 19, 23, 29}) sweep(h);
}
