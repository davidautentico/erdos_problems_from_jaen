# Erdős 142 · Sets without arithmetic progressions

[Index](../../README.md) · [Statement](https://www.erdosproblems.com/142) · [Research log](RESEARCH.md)

For each fixed integer $k\ge 3$, let $r_k(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ containing no nonconstant arithmetic progression of length $k$. Find an asymptotic formula $f_k$ such that $r_k(N)/f_k(N)\to1$ as $N\to\infty$.

**Open.** For composite $k\ge100$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. Our [exact diagonal result](proofs/exact-diagonal.md) gives $W(k)=(k-1)p+3$ if $k\ge (6s+6)(k-p)$. In particular, $W(1002)=998000$. This concerns a threshold with k varying.

The [diagonal bound](proofs/diagonal.md) concerns the first $N$ for which $r_k(N)\le N-k$. For composite $k\ge9$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. If $(3s+1)(k-p)\le k$, then $N=(k-1)p+3s(k-p)$ suffices.

Run `python3 problems/142/code/check.py` from the repository root with Python 3.9 or later to compute three small thresholds and check the arithmetic of the bounds.

## Fixed-length progressions

The [union criterion](proofs/union.md) relates the counting question to the probability that two independent uniform progression-free sets have a progression-free union. It also bounds the number of maximum sets. The criterion works at each scale. Establishing its probability estimate for every sufficiently large interval remains open.

Run `python3 problems/142/code/union_check.py` from the repository root. The program checks interpolation and equality on all 7,580 families of inclusion-minimal nonempty forbidden sets on five labelled points. It tests the interval formulas against the saved size counts, including direct pair enumeration through n=11 and a subset transform through n=16. The last two columns give the probabilities of no triple and of at most one disjoint triple in the union. A dash means the latter probability was not computed.

The [direct proof](proofs/counting-addendum.md) uses the decision tree to replace the external container theorem in the earlier argument. The [counting note](proofs/counting.md) relates $r_k(n)$ to the logarithm of the number of progression-free sets for each fixed $k\ge3$ outside an exceptional set of logarithmic density zero. The [research log](RESEARCH.md) explains the remaining obstacles.

### Reproduce the counts

From the repository root, use a C++17 compiler supporting unsigned 128-bit integers and Python 3.9 or later.

```sh
cd problems/142/code
clang++ -O3 -std=c++17 count.cpp -o /tmp/count142
/tmp/count142 3 1 30 | python3 verify_counts.py
/tmp/count142 4 1 22 | python3 verify_counts.py
python3 verify_counts.py < counts3.txt
```

The arguments are k, first n and last n (inclusive, at most 127). Each line lists k, n and the counts for sizes zero through the maximum. The program visits every permitted subset, so runtime grows quickly. To regenerate the entire table, run `/tmp/count142 3 1 69 > /tmp/counts142.txt` and compare it with `counts3.txt` using `diff`. This can take hours. The Python script checks all coefficients by brute force through n=16, checks the coefficient of size k and tests reflection parity for triples. Its summary columns are k, n, maximum size, total count and the base-two logarithm of that count divided by the maximum size.

## A test at every scale

The [single-progression note](proofs/one-progression.md) gives a sufficient condition for removing the exceptional scales in the counting comparison. Let $F$ count subsets with no progression and $G$ those with exactly one. If $G=o(F\log F)$, then $r_k(n)\sim\log_2 F$. The note also gives an unconditional estimate for $\log_2 F$ using inclusion-exclusion on subsets in which each point lies in few progressions. The smallness condition and an explicit growth rate remain open.

### Decision tree and exact checks

Run the following from the repository root.

```sh
cd problems/142/code
python3 tree.py 3 19 2
python3 tree.py 4 14 2
clang++ -O3 -std=c++17 one_triple.cpp -o /tmp/one142
/tmp/one142 30 | python3 check_one.py
python3 check_one.py < triples.txt
```

The tree arguments are k, maximum n and threshold L. The output shows the leaf count, maximum number of free coordinates, exact F, the lower estimate Q and the difference of their logarithms in bits. The implementation uses exact integer powers to select queries. It checks all subsets through n=14. The inclusion-exclusion tables can grow exponentially.

The [triple table](code/triples.txt) gives n, F, G, then the numbers of sets with minimum zero, maximum n−1 and one triple, grouped by step starting at 1. Run `/tmp/one142 73 > /tmp/one142.txt` and `diff triples.txt /tmp/one142.txt` to regenerate and compare the entire table. This search can take hours. The checker verifies all columns through n=16, checks the previous enumeration of F through n=69 and recomputes G from the step histograms.

### Simulations

The [sampling note](proofs/sampling.md) separates exact identities, integration error and unverified mixing. These experiments concern triples and supply no premise for the proof. In `problems/142/code`, run

```sh
clang++ -O3 -std=c++17 check_sample.cpp -o /tmp/check142
/tmp/check142
python3 compare.py
```

To repeat the longer runs, use `sh sample_runs.sh > /tmp/linear142.txt` and `sh log_runs.sh > /tmp/log142.txt`. The scripts fix the seeds. Random distribution implementations can differ between C++ libraries. The comparison script reads the committed files.

Both [linear](code/samples.txt) and [logarithmic](code/log_samples.txt) tables begin with n, grid resolution, measurement sweeps per grid point, seed and mode. Mode 0 increases the weight from an empty start and mode 1 decreases it from a ternary start. The linear table then reports estimated log₂ F, G/F, mean size and G/(F log₂ F). The logarithmic table reports the two estimated endpoint sums in bits, including the tail allowance in the second, and estimated G/F.

## Review history and diagonal checks

On 22 December 2026 the tracker marked the [original diagonal bound](https://erdosproblemaday.com/submission/j6nvfu) VERIFIED and the [density-one counting result](https://erdosproblemaday.com/submission/dq5mu5) PARTIAL. Both reviews were by AI and concern the earlier revisions.

Run the following from the repository root with assertions enabled.

```sh
cd problems/142/code
python3 check_diagonal.py
clang++ -O3 -std=c++17 small_diagonal.cpp -o /tmp/ep142small
/tmp/ep142small
```

The Python checks validate explicit hitting sets by scanning every residue class for every feasible step. The C++ search exhausts the upper-bound case at k=12, the first admissible k for the original bound. For large k the upper bound rests on the proof.

### Pairs reaching a common leaf

The [conditional union calculation](proofs/leaf-pairs.md) separates the effect of conditioning on the same leaf from the probability of avoiding progressions inside that leaf. For a quick check run

```sh
cd problems/142/code
python3 leaf_pairs.py 16 2 3 4
python3 leaf_obstructions.py 8 12 16
```

For the full tables, use the commands below from the same directory. Allow roughly 40 minutes on the original machine.

```sh
python3 leaf_pairs.py 48 2 3 4 > /tmp/leaf_pairs.txt
diff leaf_pairs.txt /tmp/leaf_pairs.txt
python3 leaf_obstructions.py 8 12 16 20 24 28 32 36 40 44 48 52 54 56 > /tmp/leaf_obstructions.txt
diff leaf_obstructions.txt /tmp/leaf_obstructions.txt
```

In the first table, loss is the negative binary logarithm of the probability of a free union. Pin cost is the log ratio of all compatible pairs to compatible pairs reaching a common leaf. Collision cost is the negative log probability of reaching a common leaf. Conditional loss is the negative log probability of a free union given that event. In the second table, the first two statistics give the probability of any isolated minimal constraint and their mean number under the common-leaf conditioning. The last three give the full conditional loss, the relaxed loss and their difference.

For the connected-component extension, run `python3 components.py 8 12 16 20 24 28 32 36 40 44 48 50` in the same directory. Compare with [components.txt](code/components.txt). The cutoff columns report the conditional loss in bits after ignoring union constraints on components with at most that many vertices. The individual samples remain progression-free.
