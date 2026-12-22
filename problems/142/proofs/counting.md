# Counting progression-free sets on a set of logarithmic density one

David Rosa · 21 December 2026 · AI-assisted research with Codex

**Prior work.** [Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) posted the logarithmic-density-one conclusion for every fixed $k\ge3$ on 27 November 2026. We learned of that preprint after submitting our argument. We make no priority claim for the conclusion.

### Scope and comparison

Fix $k\ge3$. Let $F(n)$ count all subsets of $[n]=\{1,\ldots,n\}$ without a nonconstant arithmetic progression of length $k$, including the empty set. Let $r(n)=r_k(n)$ denote their maximum size and $d(n)=r(n)/n$. Logs are natural unless a base is indicated. All implicit constants may depend on $k$.

[Morris, Ortega and Rué (MOR)](https://arxiv.org/pdf/2607.17746), Theorems 1.3–1.4 and 2.6–2.7, obtain a constant-factor bound on the exponent for all $k\ge3$ and a sharp exponent on an infinite subsequence for $k\ge5$. Our counting application concerns the Cameron–Erdős question (MOR, Question 1.1). We use their prime-grid idea and their statement of the Campos–Samotij container theorem. The changes are to partition into whole residue classes, control successive container sizes by a product construction, and average the resulting short scale comparison. We have not established priority.

**Claim.** Write $R(n)=\log_2 F(n)/r(n)\ge1$, since all subsets of a maximum set are allowed. For $J\ge2$,
$$
\sum_{j=1}^J \max_{2^j\le n<2^{j+1}}\log R(n)
= O_k(\sqrt J\log(2J)).
$$
In particular, off a set of logarithmic density zero,
$$r_k(n)=(1+o(1))\log_2 F(n).$$
This is partial progress related to Erdős #142. Counting the whole family is itself difficult, and the argument allows exceptional scales. It does not give the requested explicit asymptotic for every $n$.

### 1. Two comparisons

For integers $1\le a\le b$, partition into consecutive blocks of length at most $a$ to get
$$d(b)\le(1+a/b)d(a).$$
For $m=\lfloor n e^{-L}\rfloor$, with $L$ large and $L\le (\log n)/2$, we also have
$$d(m)\le e^{O(\sqrt L)}d(n).$$
Indeed, let $u=\lfloor n/(2m)\rfloor$. Use maximum sets $X,Y$ in $[m],[u]$ respectively and form $X+2m(Y-1)$. In any progression, each second difference of the low digits is divisible by $2m$ and has magnitude at most $2m-2$. Thus both digit sequences are progressions, hence both are constant. The product set lies in $[n]$ and has size $r(m)r(u)$. Now $um\gg n$, $\log u=O(L)$, and the classical Behrend lower bound $d(u)\ge\exp(-O(\sqrt{\log u}))$ applies since avoiding triples suffices (see MOR, introduction).

### 2. One container step

Set $A=100k$ and take $A\log\log n\le L\le(\log n)/2$. For any nonempty $B\subseteq[n]$ apply [MOR, Theorem 3.6](https://arxiv.org/pdf/2607.17746#page=10) to the hypergraph on $B$ of all $k$-term progressions it contains, with $p=e^{-L/(4k)}$. For large $n$, $p\le 1/(8k^2)$. Every progression-free subset is contained in some $C\subseteq B$ indexed by a fingerprint of size at most $8k^2p|B|$ in $B$. Thus the log of the number of containers is $O_k(p\log(1/p)|B|)$ by the binomial sum bound. Empty nodes can be retained unchanged.

For each $C$ there is a family $G$ of subsets of $C$ of size at least two such that every progression in $C$ contains a member of $G$ and
$$\sum_{E\in G}p^{|E|}\le p|C|.$$
Discard members larger than $k$. There remain at most $p^{1-k}|C|$ members. Each can lie in a single residue class modulo at most $\log_2 n$ distinct primes, since they must divide the difference of two of its points. By the standard lower bound $\pi(x)\gg x/\log x$, there is a prime $q\le e^{L/2}$ for which at most
$$O_k(L\log n\, e^{-L/4})|C|$$
members lie in a single class. Indeed, average the incidence count over these primes, using $p^{1-k}\le e^{L/4}$. Delete one point from each such member. Every surviving residue class is progression-free, since any progression within it would have contained a deleted point.

Partition the full ambient residue classes into consecutive strings of at most $m=\lfloor n e^{-L}\rfloor$ terms of step $q$. There are at most $n/m+q$ strings, each containing at most $r(m)$ survivors by affine rescaling. Since $qm/n\le e^{-L/2}$, we conclude that
$$|C|\le (1+O_k((\log n)^{-4})) n d(m).$$
Here $L e^{-L/4}$ decreases throughout the range and the lower endpoint suffices. This estimate holds independently of the size of the input $B$.

### 3. Paying for the fingerprints

Start from $[n]$ at $L=(\log n)/2$. At each subsequent level replace $L$ by $\max(L/2,A\log\log n)$, stopping after processing the lower endpoint once. For large $n$ there are $O(\log\log n)$ levels. At each level
$$|B|\le r(n)e^{O_k(\sqrt L)}.$$
At the first level this follows from Behrend. Later it follows from the preceding container estimate and the product comparison, since the preceding parameter is at most $2L$. Hence the log of the branching factor at any node is at most
$$O_k(r(n)L e^{-L/(4k)+O_k(\sqrt L)})\le r(n)e^{-L/(8k)}$$
for sufficiently large $n$. Summing the level maxima bounds the log of the leaf count by $O_k(r(n)(\log n)^{-4})$. Every allowed set is a subset of a leaf. Using $d(n)\le(1+m/n)d(m)$ to absorb the leaf cost proves the uniform comparison
$$\log_2 F(n)\le (1+O_k((\log n)^{-4}))n d(\lfloor n/(\log n)^A\rfloor).$$

### 4. Averaging over scales

Write $b_i=-\log d(2^i)$. Exact bisection gives $b_{i+1}\ge b_i$, and Behrend gives $b_i=O(\sqrt i)$ for $i\ge1$. For large $j$, let $h=\lceil(A+6)\log_2 j\rceil$. Uniformly for $2^j\le n<2^{j+1}$ and $m=\lfloor n/(\log n)^A\rfloor$, we have $2^{j-h}/m=O_k(j^{-6})$ and $n/2^{j+h}=O(j^{-6})$. The block comparison in Section 1 applied at both ends yields
$$0\le \log R(n)\le b_{j+h}-b_{j-h}+O_k(j^{-4}).$$
In summing the maxima up to $J$, every nonnegative increment of $b$ occurs at most $O_k(\log(2J))$ times, and the largest index is at most $J+O_k(\log(2J))$. Finitely many small indices contribute a constant. This proves the claim.

For example, discard the dyadic intervals where the maximum exceeds $j^{-1/4}$. There are $O_k(J^{3/4}\log(2J))$ such intervals up to index $J$. Each contributes bounded harmonic weight. Thus the discarded integers have harmonic weight $o(\log X)$ up to $X$, as asserted.
