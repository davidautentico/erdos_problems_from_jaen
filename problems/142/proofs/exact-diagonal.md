# Exact diagonal mixed van der Waerden numbers near a prime

David Rosa · 22 December 2026 · AI-assisted research with Codex

Let $r_k(n)$ denote the largest size of a subset of $[1,n]$ with no nonconstant arithmetic progression of length $k$. Define $W(k)=w_2(k;k)=\min\{n:r_k(n)\le n-k\}$. Thus $W(k)$ is the first length at which no set of at most $k-1$ points hits every such progression. Failure of a hitting set persists on all longer intervals by restriction.

**Theorem.** For composite $k\ge100$, put $s=\lfloor\sqrt k\rfloor$, let $p$ be the largest prime below $k$ and put $g=k-p$. If $k\ge(6s+6)g$, then
$$W(k)=(k-1)p+3.$$

The first case with $g\ge3$ under these hypotheses is $k=352$. Here $p=349$, $s=18$ and $(6s+6)g=342\le352$, giving $W(352)=351\cdot349+3=122502$. The formula also gives $W(1002)=998000$. The fixed-length asymptotic in Erdős #142 remains open.

**Prior work.** [Maran, Reddy, Sharma and Tripathi (2018), Table 1](https://doi.org/10.1216/RMJ-2018-48-3-885) give the lower bound and the upper bound $k(k-1)+1$ for composite $k$. Their Theorem 2.9 settles $k=p+1$. The case $k=p+2$ is their Conjecture 4.1, proved publicly in November 2026, including by [Hrishikesh Huilgolkar](https://github.com/hrishikeshio/mixed-van-der-waerden-proofs). The [tracker review](https://erdosproblemaday.com/submission/28b2n2) therefore identifies $g\ge3$ as the range to compare for novelty.

Our [earlier bound](https://erdosproblemaday.com/submission/j6nvfu) gave an upper endpoint of $(k-1)p+3sg$ under a weaker hypothesis. The new steps are a rigidity argument for one end of the hitting set and propagation along a prime-step progression. Priority beyond these comparisons is unverified.

## 1. Lower bound

Write $N=(k-1)p+2$. Take the $k-2$ points $1+ip$ for $1\le i\le k-2$, together with $N$. The maximum possible step is $p$. At step $p$ both starts 1 and 2 are covered. At any smaller positive step $d$, consider a progression avoiding $N$. It lies in $[1,N-1]$ and hits the class 1 modulo $p$ since its first $p$ terms visit every class. If this visit is at 1 or $N-1$, the point is an endpoint of the progression. Moving $p$ terms inward is possible since $k>p$, and gives one of the chosen interior points. This proves $W(k)>N$.

## 2. A local cost and its location

Suppose $n=N+1$ admits a hitting set. Pad to $k-1$ points $x_1<\cdots<x_{k-1}$, with sentinels $x_0=0$ and $x_k=n+1$. The gaps $a_i=x_i-x_{i-1}$ are at most $k$ by step one. The total deficit is
$$D=\sum_{i=1}^k(k-a_i)=k+(k-1)g-4.$$

For $2\le d\le s$ mark a gap interval $[a,a+d]\subseteq[1,k]$ whenever $x_a,\ldots,x_{a+d-1}$ miss a residue modulo $d$. Its deficit is at least $k$. Indeed the open interval between $x_{a-1}$ and $x_{a+d}$ contains fewer than $kd$ integers, or the missing class would give an unhit progression. Thus its $d+1$ gaps sum to at most $kd$.

Every interior gap greater than $p$ lies strictly inside some marked interval. Such a gap is composite and has a divisor $2\le d\le s$. Take any $d$ consecutive points containing both ends of the gap. Two residues coincide.

Let $m$ be the maximum number of pairwise disjoint marked intervals. Expanding each selected interval by $s-1$ gap indices on both sides covers every interior gap greater than $p$, since its witnessing interval meets one of the selected intervals. Each expansion has length at most $3s-1$. Consequently
$$D\ge mk+(k-2-m(3s-1))g.$$
For $m\ge2$ the right side exceeds $D$ by at least $k-(6s-1)g+4>0$. Thus $m\le1$.

## 3. Rigidity of a string of points

Consider a string of at least $s$ consecutive hitting points in which every $d$ consecutive points give all residues modulo $d$ for each $2\le d\le s$. Every gap of this string is odd and at most $p$, by the same divisor argument. Write its excess on a gap as $p-a_i$.

If the gaps are not all $p$, let $d\le s$ be the first modulus for which some gap differs from $p$ modulo $d$. Such a modulus exists since $\operatorname{lcm}(1,\ldots,s)\ge s(s-1)(s-2)/2>k$ for $s\ge10$. We have $d\ge3$.

Every stretch of $d-1$ gaps contains a discrepancy modulo $d$. Otherwise its $d$ points run through all residues in steps of $p$. Sliding the window by one replaces the outgoing residue by the same residue. Hence that pattern extends in both directions, a contradiction. Each discrepancy costs a positive multiple of $\operatorname{lcm}(1,\ldots,d-1)$ by minimality. For $d\ge4$ this is at least $(d-1)(d-2)\ge2(d-1)$. For $d=3$ each pair of successive gaps must have the same nonzero residue modulo 3, since otherwise the outer two points coincide modulo 3. So every gap differs from $p$ modulo 3 and costs at least two by parity.

In particular, on **any** segment of $h$ gaps in a nonconstant or non-$p$ string as above the excess is at least $2(h-s)$, by dividing it into blocks of $d-1$ gaps and dropping a remainder.

## 4. Finding a long final progression

If there are no marks, apply Section 3 to the whole string of points. The excess on the $k-2$ interior gaps is at most $D-(k-2)g=k+g-4$, smaller than $2(k-2-s)$. Thus all interior gaps equal $p$.

Otherwise all marked intervals meet pairwise and therefore have a common index. Reflect the interval of integers if necessary so some common index is at most $(k+1)/2$. Let $z$ be the largest left endpoint of a mark. It is itself common and $z\le(k+1)/2$. Fix a mark $I$ starting at $z$.

Use the global quantity $E=\sum_i(p-a_i)_+$. Every interior gap greater than $p$ is strictly inside a mark containing $z$, hence lies in $[z-s+1,z+s-1]$. Each such gap and each end gap exceeds $p$ by at most $g$. Therefore
$$E=D-kg+\sum_i(a_i-p)_+\le k+2sg-4.$$
The same bound holds in the unmarked case.

The tail $x_{z+1},\ldots,x_{k-1}$ satisfies Section 3 because a mark entirely to the right of $z$ is impossible. The $h=k-z-s-1$ tail gaps indexed by $z+s+1,\ldots,k-1$ lie beyond $I$. Their excess is at most $E-(k-(s+1)g)$, since the mark itself contributes at least $k-(s+1)g$ to $E$. Hence their excess is at most $(3s+1)g-4$. If the tail were not spaced by $p$, this would imply
$$k-4s-3\le2(h-s)\le(3s+1)g-4.$$
This is impossible. For $g\ge2$, $k-(3s+1)g\ge(3s+5)g>4s$, and for $g=1$ use $k\ge s^2$ and $s\ge10$.

Thus in either case the final $3s$ points have spacing $p$, since $(k-3)/2\ge3s$.

## 5. Propagation toward the left

For an integer $X$, suppose $X+p,\ldots,X+3sp$ are hitting points and $X>3sg$. We claim $X$ is also a hitting point.

If it is absent, consider $[X-3sg,X+3sp]$. Besides the $3s$ listed points there are at most two other hitting points. Indeed three more would give at least $3s+2$ consecutive gaps with total length at most $3sp+3sg$. This forces $E\ge 2p-3sg>k+2sg-4$ by the hypothesis.

For every $1\le d\le3s$ consider the $k$ terms of step $d$ from $X-dg$ to $X+dp-d$. They are in the ambient interval. None of the listed points is a term, since $d<p$ and $d\mid jp$ with $1\le j<d$ is impossible. Thus one of the at most two other points $y$ satisfies $d\mid(y-X)$. The product of their absolute differences from $X$ is positive, at most $(3sp)^2$, and divisible by $\operatorname{lcm}(1,\ldots,3s)$.

This is impossible. Every binomial coefficient $\binom{3s}{j}$ divides this least common multiple, since for each prime power at most $3s$ its contribution to the factorial valuation difference is zero or one. So the least common multiple is at least $2^{3s}/(3s+1)>9(s+1)^6>(3sp)^2$. The middle inequality holds at $s=10$ and the ratio of the two sides increases thereafter.

Finally $x_{k-1}\ge n+1-k=(k-2)p+4-g$, so $x_{k-1}-(k-3)p\ge p+4-g>3sg$. Repeated propagation supplies at least $k-2$ points in a single residue class modulo $p$. Only one other point is available. The three progressions of step $p$ starting at 1, 2 and 3 require three distinct classes, a contradiction.
