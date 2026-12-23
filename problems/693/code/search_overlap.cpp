// Optional deterministic search for the two words verified by overlap.py.
// Compile with a C++17 compiler. The integer checker needs no search.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <random>
#include <vector>

bool search(int n, int m, int h, int q, int attempts) {
    const int first = n*n+1-m-h, size = m+h-1;
    std::vector<int> original(size);
    for (int j = 0; j < size; ++j) {
        for (int d = n+1; d < 2*n; ++d) {
            if ((first+j+1) % d == 0) original[j] = 1;
        }
    }

    // Fix an empty window at a minimum in the interior, preserving the ends.
    int minimum = h+1, location = 0;
    for (int j = h; j < m-h; ++j) {
        int count = 0;
        for (int k = 0; k < h; ++k) count += original[j+k];
        if (count < minimum) {
            minimum = count;
            location = j;
        }
    }
    std::vector<int> free_bits;
    for (int i = h; i < size-h; ++i) {
        if (i < location || i >= location+h) free_bits.push_back(i);
    }
    // Ensure every class has both bit values after moving the interior ones.
    for (int a = 0; a < q; ++a) {
        int ones = 0, zeros = 0;
        for (int j : free_bits) {
            if (j % q == a) original[j] ? ++ones : ++zeros;
        }
        if (!ones || zeros <= minimum) return false;
    }

    std::mt19937 gen(693);
    auto pick = [&]() { return free_bits[gen() % free_bits.size()]; };
    std::vector<int> bits, delta(q*h);
    auto flip = [&](int i) {
        const int change = 1-2*bits[i];
        bits[i] += change;
        int cost = 0;
        // Update the sum of squared discrepancies, indexed by lag and
        // residue of the left endpoint. Update repeated entries in order.
        auto update = [&](int index) {
            int& z = delta[index];
            z += change;
            cost += 2*z*change-1;
        };
        for (int d = 1; d < h; ++d) {
            if (bits[i+d]) update(d*q+i%q);
            if (bits[i-d]) update(d*q+(i-d)%q);
        }
        return cost;
    };
    constexpr int steps = 50000;
    for (int r = 0; r < attempts; ++r) {
        bits = original;
        std::fill(delta.begin(), delta.end(), 0);
        int cost = 0;
        for (int i = location; i < location+h; ++i) {
            if (!bits[i]) continue;
            int j;
            do { j = pick(); } while (bits[j] || j%q != i%q);
            cost += flip(i);
            cost += flip(j);
        }
        for (int z = 0; z < steps && cost; ++z) {
            const int i = pick();
            int j;
            do { j = pick(); } while (bits[i] == bits[j] || j%q != i%q);
            int increment = flip(i);
            increment += flip(j);
            const double temp = 0.08 + 4.0*(1.0-double(z)/steps);
            if (increment <= 0 || double(gen())/gen.max() < std::exp(-increment/temp)) {
                cost += increment;
            } else {
                flip(j);
                flip(i);
            }
        }
        if (!cost) {
            std::cout << n << " " << m << " " << h << " " << q << "\n";
            for (int bit : bits) std::cout << bit;
            std::cout << "\n";
            return true;
        }
    }
    return false;
}

int main() {
    return search(169, 192, 14, 1, 2000) && search(216, 120, 8, 2, 100) ? 0 : 1;
}
