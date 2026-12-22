// Second computation of the n=50 row. Use decreasing sites and recompute
// every blocked site directly from all selected pairs in each recursive call.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>

using Mask = std::uint64_t;
constexpr int n = 50;
constexpr Mask full = (Mask(1) << n) - 1;
Mask histogram[n]{};

void search(Mask x, int upper) {
    Mask blocked = 0;
    for (int d = 1; d <= 24; ++d) {
        Mask middle = (x << d) & (x >> d);
        Mask pairs = x & (x >> d);
        blocked |= middle | (pairs >> d) | (pairs << (2*d));
    }
    assert(!(blocked & x));
    Mask available = full & ~blocked;
    int peak = 0;
    for (int d = 24; d > 0; --d) {
        Mask centers = (available << d) & (available >> d) & available;
        peak = std::max(peak, __builtin_popcountll(centers));
    }
    ++histogram[peak];
    for (Mask c = available & ((Mask(1) << upper) - 1); c; c &= c-1)
        search(x | (c & -c), __builtin_ctzll(c));
}

int main() {
    search(0, n);
    Mask total = 0;
    for (Mask count : histogram) total += count;
    std::cout << n << ' ' << total;
    for (int i = 0; i <= 48; ++i) std::cout << ' ' << histogram[i];
    std::cout << '\n';
}
