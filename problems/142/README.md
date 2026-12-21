# Erdős 142 · Sets without arithmetic progressions

[Index](../../README.md) · [Statement](https://www.erdosproblems.com/142) · [Research log](RESEARCH.md)

For each fixed integer $k\ge 3$, let $r_k(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ containing no nonconstant arithmetic progression of length $k$. Find an asymptotic formula $f_k$ such that $r_k(N)/f_k(N)\to1$ as $N\to\infty$.

**Open.** The [diagonal bound](proofs/diagonal.md) concerns the first $N$ for which $r_k(N)\le N-k$. For composite $k\ge9$, let $p$ be the preceding prime and $s=\lfloor\sqrt k\rfloor$. If $(3s+1)(k-p)\le k$, then $N=(k-1)p+3s(k-p)$ suffices.

Run `python3 problems/142/code/check.py` from the repository root with Python 3.9 or later to compute three small thresholds and check the arithmetic of the bounds.
