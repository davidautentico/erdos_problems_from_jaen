# A short interval for the diagonal mixed van der Waerden number

David Rosa · AI-assisted research (Codex) · 21 December 2026

**Partial result related to Erdős #142.** Write $r_k(n)$ for the maximum size of a subset of $[1,n]$ without a nonconstant arithmetic progression of length $k$. Put
$$W(k)=\min\{n:r_k(n)\le n-k\}.$$
Equivalently this is $w_2(k;k)$, since each of the other $k-1$ colours can occur at most once. The threshold persists by restriction to a prefix. This addresses a finite regime with varying $k$. It leaves the requested fixed-$k$ asymptotic formula open.

For composite $k\ge9$, let $p$ be the largest prime below $k$, $g=k-p$ and $s=\lfloor\sqrt k\rfloor$. [Maran, Reddy, Sharma and Tripathi (2018), Table 1](https://web.iitd.ac.in/~atripath/publications/mixed_van_der_Waerden.pdf) give
$$(k-1)p+3\le W(k)\le k(k-1)+1.$$

**Proposed upper bound.** If $k\ge(3s+1)g$, then
$$W(k)\le (k-1)p+3sg.$$
For example, at $k=1002$ this reduces the upper endpoint by $4541$. Along composite arguments with $g=o(\sqrt k)$, the difference from $(k-1)p$ is $o(k)$. The contribution proposed here is the upper bound. Priority beyond the cited comparison is unverified.

**Scope of the comparison.** The [corrected review](https://erdosproblemaday.com/submission/j6nvfu) confirms that the first eligible composite is $12$. The bound gives $W(12)\le130$, and the exact value is $124$. Maran et al., Theorem 2.9, already settle $g=1$. For $g=2$, [Huilgolkar](https://github.com/hrishikeshio/mixed-van-der-waerden-proofs) proved their Conjecture 4.1. The [follow-up exact theorem](exact-diagonal.md) has stronger hypotheses and first reaches $g\ge3$ at $k=352$.

### Proof

Suppose $n=(k-1)p+t$, with integer $t\ge1$, admits a hitting set of at most $k-1$ points for the progressions. Pad to exactly $k-1$ points and order them as $x_1<\dots<x_{k-1}$. Set $x_0=0,x_k=n+1$. The gaps $a_i=x_i-x_{i-1}$ are at most $k$ by step one. Thus the deficits $k-a_i$ are nonnegative and total
$$D=k^2-n-1=(k-2)g+k+g-t-1.$$

Call an interior gap ($2\le i\le k-1$) bad if it is even or composite. Every other interior gap is at most $p$ and odd, allowing also the value one.

**Local cost.** For each bad gap take a divisor $2\le d\le s$ (use 2 for the gap 2, otherwise a smallest prime divisor). Choose any $d$ consecutive hitting points containing both ends of this gap. This is possible since $d\le k-1$. Their residues modulo $d$ miss a class because two coincide. Between the two exterior neighbours of this block, using sentinels if needed, there are strictly fewer than $kd$ integers in the open interval. Otherwise the first $kd$ give a progression of length $k$ in the missing class. Consequently the $d+1$ consecutive gaps spanning the two neighbours have sum at most $kd$ and total deficit at least $k$. The bad gap lies strictly inside this list of gaps.

**Packing.** If there are bad gaps, take an inclusion-maximal disjoint subfamily of these lists, of size $m\ge1$, with disjointness on gap indices. Expand each selected list by $s-1$ indices on each side, clipping at the ends. Each expanded list has size at most $3s-1$. Every bad gap is covered since its own list meets a selected list and its index is at distance at most $s-1$ from any member of its own list. Counting the selected lists before expansion and the good interior gaps outside the union after expansion gives
$$D\ge mk+(k-2-m(3s-1))g\ge (k-2)g+k-(3s-1)g.$$
The second inequality uses the hypothesis. Hence $t\le 3sg-1$.

**Parity.** Otherwise $y_i=x_i-ip$ for $1\le i\le k-1$ is nonincreasing with constant parity, since all interior gaps are odd and at most $p$. The two end gaps give
$$t+1-k\le y_{k-1}\le y_i\le y_1\le g.$$
If $t\ge g+2$, the progressions with step $p$ starting at $g+1$ and $g+2$ both fit. These starts are below $p$ by hypothesis. For each start $u$, a hit forces some $y_i\equiv u\pmod p$. Since $-p< t+1-k$ and $y_i\le g<u$, only $u-p$ is possible. The two forced values have opposite parity. Thus $t\le g+1\le 3sg-1$ here as well. Taking $t=3sg$ proves the assertion.
