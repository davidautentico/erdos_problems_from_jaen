# Erdős 142 · Sets without arithmetic progressions

[Index](../../README.md) · [Statement](https://www.erdosproblems.com/142) · [Research log](RESEARCH.md)

For each fixed integer $k\ge 3$, let $r_k(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ containing no nonconstant arithmetic progression of length $k$. Find an asymptotic formula $f_k$ such that $r_k(N)/f_k(N)\to1$ as $N\to\infty$.

**Open.** The [diagonal bound](proofs/diagonal.md) concerns the first $N$ for which $r_k(N)\le N-k$. For composite $k\ge9$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. If $(3s+1)(k-p)\le k$, then $N=(k-1)p+3s(k-p)$ suffices.

Run `python3 problems/142/code/check.py` from the repository root with Python 3.9 or later to compute three small thresholds and check the arithmetic of the bounds.

## Fixed-length progressions

The [counting note](proofs/counting.md) relates $r_k(n)$ to the logarithm of the number of progression-free sets for each fixed $k\ge3$ outside an exceptional set of logarithmic density zero. The [research log](RESEARCH.md) explains the remaining obstacles.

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
