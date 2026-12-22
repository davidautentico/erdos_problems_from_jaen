// Exclude a coloring of 185 points with at most five hits of steps <=44.
// Read the complete native output of seeds.cpp. See proofs/joint.md.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <string>
#include <thread>
#include <vector>

using Word = unsigned __int128;
using Count = std::uint64_t;
// NEXT_LENGTH tests only the 186-term cases with a class having <=2 hits.
#ifdef NEXT_LENGTH
constexpr bool next_length = true;
#else
constexpr bool next_length = false;
#endif
constexpr int length = next_length ? 186 : 185;
constexpr int outside = next_length ? 0 : 2;
constexpr int cap = 44;
constexpr int budget = next_length ? 7 : 5;
constexpr int size_limit = 94;

void require(bool ok) {
    if (!ok) {
        std::cerr << "Check failed\n";
        std::abort();
    }
}

inline Word bit(int i) { return Word(1) << i; }
inline int weight(Word x) {
    return __builtin_popcountll(Count(x)) + __builtin_popcountll(Count(x >> 64));
}
inline int first(Word x) { // x is nonzero
    return Count(x) ? __builtin_ctzll(Count(x)) : 64+__builtin_ctzll(Count(x >> 64));
}

struct Test {
    Word known, rest;
    bool exterior;
};
struct Condition {
    Word mask;
    int color, cost; // color 2 means either color for a test internal to the second class
};
struct Node {
    Word forward[2], back[2], at;
    Condition conditions[256];
    int count, mixed;
};

struct Solver {
    int parity, free_size, fixed_hits;
    Word fixed;
    Node nodes[size_limit];
    std::vector<Test> tests;
    Count visits[3]{}, cases[3]{}, leaves[3]{};

    explicit Solver(int p) : parity(p), free_size(next_length ? 93 : 92+p) {
        // Zero-based. At length 185 parity 1 is the shorter class.
        require(!next_length || !p);
        for (int d = 1; d <= cap; ++d)
            for (int a = 0; a+4*d < length; ++a) {
                Word mask[2]{};
                for (int i = a; i <= a+4*d; i += d)
                    mask[i%2] |= bit(i/2);
                if (mask[1-p])
                    tests.push_back({mask[p], mask[1-p], a < outside || a+4*d >= length-outside});
            }
        // Keep the mixed conditions first at each node.
        std::stable_sort(tests.begin(), tests.end(), [](auto a, auto b) {
            return bool(a.known) > bool(b.known);
        });
    }

    void leaf(Word y) {
        std::string w;
        for (int i = 0; i < length; ++i)
            w += char('0' + (((i%2 == parity ? fixed : y) >> (i/2)) & 1));
        if (next_length) {
            // At 186 count all candidates with at most seven short hits.
            // Each must have exactly seven, and acquire a further hit at step 45.
            int hits = 0, long_hits = 0;
            for (int d = 1; d <= 45; ++d)
                for (int a = 0; a+4*d < length; ++a) {
                    int j = 1;
                    while (j <= 4 && w[a+j*d] == w[a]) ++j;
                    if (j == 5) (d == 45 ? long_hits : hits)++;
                }
            require(hits == 7 && long_hits > 0);
            ++leaves[fixed_hits];
            return;
        }
        std::cerr << "Surviving word " << w << "\n";
        std::abort();
    }

    void search(int i, Word y, int left, int mixed, Word zero, Word one) {
        ++visits[fixed_hits];
        if (i == free_size) {
            leaf(y);
            return;
        }
        // Distinct future positions with an unavoidable binary conflict.
        Word both = zero & one;
        if (both && weight(both) > mixed) return;
        const Node &b = nodes[i];
        int cross[2] = {weight(b.back[0] & ~y), weight(b.back[1] & y)};
        for (int k = 0; k < b.mixed; ++k) {
            auto r = b.conditions[k];
            if ((y & r.mask) == (r.color ? r.mask : 0)) cross[r.color] += r.cost;
        }
        if (cross[0] > mixed && cross[1] > mixed) return;
        int cost[2] = {cross[0], cross[1]};
        for (int k = b.mixed; k < b.count; ++k) {
            auto r = b.conditions[k];
            Word v = y & r.mask;
            if (!v) cost[0] += r.cost;
            else if (v == r.mask) cost[1] += r.cost;
            if (cost[0] > left && cost[1] > left) return;
        }
        zero &= ~b.at;
        one &= ~b.at;
        for (int c : {0, 1}) {
            if (cross[c] > mixed || cost[c] > left) continue;
            int remain = left-cost[c];
            search(i+1, c ? y|b.at : y, remain, std::min(mixed-cross[c], remain),
                   c ? zero : zero|b.forward[0], c ? one|b.forward[1] : one);
        }
    }

    void solve(Word x, int q) {
        fixed = x;
        fixed_hits = q;
        ++cases[q];
        Word adj[size_limit][2]{};
        std::vector<Condition> clauses;
        clauses.reserve(1800);
        for (auto r : tests) {
            Word ones = r.known & x;
            if (ones && ones != r.known) continue;
            int c = ones != 0;
            if (!r.exterior && weight(r.rest) == 2) {
                int i = first(r.rest), j = first(r.rest ^ bit(i));
                require(!(adj[i][c] & bit(j)));
                adj[i][c] |= bit(j);
                adj[j][c] |= bit(i);
            } else {
                clauses.push_back({r.rest, r.known ? c : 2, r.exterior ? budget+1 : 1});
            }
        }

        // Heuristic only. Select vertices with many edges in both colors
        // and many neighbors already selected. Check we get a permutation.
        int score[size_limit], rank[size_limit];
        for (int j = 0; j < free_size; ++j) {
            int u = weight(adj[j][0]), v = weight(adj[j][1]);
            score[j] = 3*(u+v)+5*std::min(u,v)-std::abs(2*j-free_size+1)/4;
        }
        Word seen = 0;
        for (int i = 0; i < free_size; ++i) {
            int j = std::max_element(score, score+free_size)-score;
            require(!(seen & bit(j)));
            score[j] = -10000;
            for (Word r = (adj[j][0]|adj[j][1]) & ~seen; r; r &= r-1)
                score[first(r)] += 15;
            rank[j] = i;
            Node &b = nodes[i];
            b.at = bit(j);
            b.count = b.mixed = 0;
            for (int c : {0, 1}) {
                b.forward[c] = adj[j][c] & ~seen;
                b.back[c] = adj[j][c] & seen;
            }
            seen |= b.at;
        }
        for (auto r : clauses) {
            int last = -1;
            for (Word s = r.mask; s; s &= s-1) last = std::max(last, rank[first(s)]);
            Node &b = nodes[last];
            r.mask ^= b.at;
            require(b.count < 256 && r.mask);
            b.conditions[b.count++] = r;
            if (r.color != 2) {
                require(b.mixed+1 == b.count);
                b.mixed = b.count;
            }
        }
        // In a tie the shorter class is fixed. With the longer class
        // fixed the other class must have at least q+1 internal hits.
        search(0, 0, budget-q, budget-2*q-(!next_length && parity == 0), 0, 0);
    }
};

// Cost of adding color c on the low-bit end. Parameter n excludes c.
int extra(Word x, int n, int c) {
    int count = 0;
    for (int d = 1; d <= cap/2 && 4*d <= n; ++d) {
        int j = 1;
        while (j <= 4 && int((x >> (j*d-1)) & 1) == c) ++j;
        count += j == 5;
    }
    return count;
}

Word reverse_bits(Word x, int n) {
    Word y = 0;
    while (n--) {
        y = 2*y+(x&1);
        x >>= 1;
    }
    return y;
}

void endpoints(Solver &solver, Word x, int n, int q) {
    if (q > 2) return;
    Word mask = bit(n+2)-1;
    for (int lo : {0, 1}) {
        if (extra(x, n, lo)) continue;
        Word y = 2*x+lo, r = reverse_bits(y, n+1);
        for (int hi : {0, 1}) {
            if (extra(r, n+1, hi)) continue;
            Word z = y+bit(n+1)*hi, back = 2*r+hi;
            // Minimize modulo complement before comparing orientations.
            if (std::min(z,z^mask) <= std::min(back,back^mask)) solver.solve(z,q);
        }
    }
}

// Reflection exchanges the classes at 186. Generate the full class
// by adding three low-end bits, keeping at most two internal hits.
void next_case(Solver &solver, Word x, int n, int q) {
    if (q > 2) return;
    for (int c : {0, 1}) {
        int added = extra(x,n,c);
        if (n < 92) next_case(solver,2*x+c,n+1,q+added);
        else if (q+added <= 2) solver.solve(2*x+c,q+added);
    }
}

#ifndef JOINT_TEST
int main(int argc, char **argv) {
    require(argc == 2);
    int jobs = std::atoi(argv[1]);
    require(1 <= jobs && jobs <= 64);
    std::vector<Word> words;
    Count counts[3]{};
    Word raw;
    Count extended[3]{};
    while (auto bytes = std::fread(&raw, 1, sizeof(raw), stdin)) {
        require(bytes == sizeof(raw));
        require((raw >> 90) <= 2 && !(raw & bit(89)));
        Word x = raw & (bit(90)-1);
        // Recompute every internal count by mask intersections.
        int q = 0;
        for (int d = 1; d <= 22; ++d) {
            Word ones = x, zeros = ~x;
            for (int j = 1; j <= 4; ++j) {
                ones &= x >> (j*d);
                zeros &= ~(x >> (j*d));
            }
            q += weight((ones | zeros) & (bit(90-4*d)-1));
        }
        require(q == int(raw >> 90));
        ++counts[q];
        for (int c : {0, 1}) extended[q] += !extra(x,90,c);
        words.push_back(raw);
    }
    require(std::feof(stdin) && !std::ferror(stdin));
    std::sort(words.begin(), words.end());
    require(std::adjacent_find(words.begin(), words.end()) == words.end());
    require(counts[0] == 55944 && counts[1] == 522304 && counts[2] == 3383987);
    require(extended[0] == 50988 && extended[1] == 428465 && extended[2] == 2543195);
    for (int q : {0, 1, 2}) std::cout << q << " hits, " << counts[q] << " seeds\n";
    std::atomic<std::size_t> next{0};
    std::vector<std::thread> threads;
    std::vector<std::array<std::unique_ptr<Solver>,2>> workers(jobs);
    for (auto &pair : workers) threads.emplace_back([&] {
        pair[0] = std::make_unique<Solver>(0);
        if (!next_length) pair[1] = std::make_unique<Solver>(1);
        for (;;) {
            auto i = next++;
            if (i >= words.size()) break;
            Word x = words[i] & (bit(90)-1);
            int q = words[i] >> 90;
            if (next_length) {
                next_case(*pair[0],x,90,q);
                continue;
            }
            endpoints(*pair[1], x, 90, q);
            for (int c : {0, 1}) endpoints(*pair[0], 2*x+c, 91, q+extra(x,90,c));
        }
    });
    for (auto &t : threads) t.join();
    for (int p : {0, 1}) for (int q : {0, 1, 2}) {
        if (p && next_length) continue;
        Count cases = 0, visits = 0, leaves = 0;
        for (auto &pair : workers) {
            cases += pair[p]->cases[q];
            visits += pair[p]->visits[q];
            leaves += pair[p]->leaves[q];
        }
        std::cout << 93-p << " positions, " << q << " hits, " << cases
                  << " classes, " << visits << " visits";
        if (next_length) std::cout << ", " << leaves << " completions";
        std::cout << '\n';
    }
    if (next_length) std::cout << "All 186 completions have seven short hits and a step-45 hit\n";
    else std::cout << "No surviving completion\n";
}
#endif
