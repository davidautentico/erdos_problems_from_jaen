// Generate the middle 90 positions of a parity class for joint.cpp.
// Compile with -O3 -std=c++17 -pthread. Usage: seeds WORKERS > seeds.bin
// Output consists of native unsigned 128-bit words; bits 90-91 store cost.
#include <cstdio>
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

struct Seeds {
    std::vector<Word> words;
    Count counts[3]{};
    void flush() {
        require(std::fwrite(words.data(), sizeof(Word), words.size(), stdout)==words.size());
        words.clear();
    }
    template<int spare>
    void prefixes(Word x, int k) {
        if (k == 90) {
            words.push_back(x | (Word(2-spare) << 90));
            ++counts[2-spare];
            if (words.size() == 4096) flush();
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
        int left = 2-direct(s, loc);
        if (left == 2) prefixes<2>(x, split);
        if (left == 1) prefixes<1>(x, split);
        if (left == 0) prefixes<0>(x, split);
    }
};

int main(int argc, char **argv) {
    require(argc == 2);
    int jobs = std::atoi(argv[1]);
    require(1 <= jobs && jobs <= 64);
    prepare();
    std::atomic<unsigned> next{0};
    std::vector<Seeds> parts(jobs);
    std::vector<std::thread> threads;
    for (auto &part : parts) threads.emplace_back([&] {
        for (;;) {
            unsigned x = next++;
            if (x >= 1u << (split-1)) break;
            if (x%256 == 0) std::cerr << "Job " << x << " of 8192\n";
            part.job(x);
        }
        if (!part.words.empty()) part.flush();
    });
    for (auto &t : threads) t.join();
    require(std::fflush(stdout)==0);
    for (int q : {0, 1, 2}) {
        Count n = 0;
        for (auto &p : parts) n += p.counts[q];
        std::cerr << q << " hits, " << n << " seeds\n";
    }
}
