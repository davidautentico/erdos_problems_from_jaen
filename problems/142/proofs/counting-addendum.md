# A direct proof of the logarithmic-density theorem

David Rosa · 22 December 2026 · AI-assisted research with Codex

**Prior work.** [Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) posted the logarithmic-density-one conclusion for every fixed $k\ge3$ on 27 November 2026. We learned of that preprint after submitting our argument. We make no priority claim for the conclusion.

The [review of dq5mu5](https://erdosproblemaday.com/submission/dq5mu5) left the external container theorem unchecked. Here is a replacement for Sections 1–3 of the [original note](counting.md). It uses the elementary decision tree proved in Sections 1–2 of the [single-progression note](one-progression.md). Neither the external container theorem nor a covering hypergraph is needed.

For fixed $k\ge3$ write $r(n)=r_k(n)$, $d(n)=r(n)/n$ and let $F(n)$ count all progression-free subsets. Put $u=\ln n$, $L=u^{12}$, $A=100k$, $m=\lfloor n/u^A\rfloor$ and $Q=\lfloor u^{40k}\rfloor$.

The tree has log leaf count $O_k(r(n)\ln u/u^6)=O_k(r(n)u^{-4})$. In a leaf with free set $S$, the number of progressions in $S$ is at most $|S|L^{k-1}/k$, by the terminal degree bound. Each progression lies inside one residue class modulo at most $\log_2 n$ primes, since each prime must divide its step. Thus for some prime $q\le Q$, the number of such progressions is at most
$$
\frac{|S|L^{k-1}\log_2 n}{k\pi(Q)}
=O_k\left(|S|u^{12(k-1)+1-40k}\ln u\right)
=O_k(|S|u^{-4}).
$$
Here $Q\ge u^{40k}/2$ for large $n$. The elementary estimate $\pi(Q)\gg Q/\ln Q$ follows by bounding $\binom{2a}{a}$ between $4^a/(2a+1)$ and $(2a)^{\pi(2a)}$ at $a=\lfloor Q/2\rfloor$. For the upper bound each prime contributes a power at most $2a$, by the factorial valuation formula.

Remove one point of each of the listed progressions. Splitting each residue class into strings of at most $m$ terms of step $q$ then gives
$$
(1-O_k(u^{-4}))|S|\le(n/m+q)r(m),\qquad qm/n\le u^{-60k}.
$$
Thus $|S|\le(1+O_k(u^{-4}))n d(m)$. The number of completions is at most $2^{|S|}$, since positive pins are fixed. The leaf cost is absorbed using $d(n)\le(1+m/n)d(m)$ by elementary blocking. We conclude
$$\log_2 F(n)\le (1+O_k(u^{-4}))n d(m).$$

For completeness, write $b_i=-\ln d(2^i)$. These numbers are nondecreasing by bisection and $O(\sqrt i)$ by the digit construction below. For $2^j\le n<2^{j+1}$ let $h=\lceil(A+6)\log_2 j\rceil$. For large $j$, $m\ge n/(2u^A)$, $2^{j-h}/m=O_k(j^{-6})$, and $n/2^{j+h}=O(j^{-6})$. Applying the same block inequality to $d(m)$ and $d(2^{j+h})$ gives
$$
0\le \ln\frac{\log_2 F(n)}{r(n)}\le b_{j+h}-b_{j-h}+O_k(j^{-4}).
$$
Summing the dyadic maxima up to $J$ counts each increment of $b$ at most $O_k(\log(2J))$ times up to index $J+O_k(\log(2J))$. This gives the original $O_k(\sqrt J\log(2J))$ estimate. Discarding intervals with maximum above $j^{-1/4}$ costs $O_k(J^{3/4}\log(2J))$ intervals, each of bounded harmonic weight. This establishes logarithmic density one. The exceptional set remains possible.

**Digit bound used in both proofs.** In the classical Behrend construction take $D=\lceil\sqrt{\ln n}\rceil$, $b=\lfloor n^{1/D}/2\rfloor$ and digits from 0 to $b-1$ in base $2b$. Among the $b^D$ strings some squared Euclidean norm occurs at least $b^D/(1+D(b-1)^2)$ times. An arithmetic triple would be coordinatewise by reduction modulo the base and division, since digit second differences have magnitude below $2b$. Strict convexity of the squared norm excludes three distinct points on this sphere in progression. After adding one these integers lie in $[n]$. Since $b\ge n^{1/D}/4$ for large $n$, the displayed size is at least $n\exp(-O(\sqrt{\ln n}))$. Avoiding triples suffices for every $k\ge3$.
