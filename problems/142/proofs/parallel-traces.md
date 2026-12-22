# Trace covers on disjoint progressions

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use the [trace-cover definitions](trace-compression.md) on an induced ground set $V\subseteq[n]$. Suppose its only $k$-term progressions are disjoint, with $m_d$ of step $d$. First we estimate the minimum number of rows to within a polynomial factor for one step. The lower certificates also work inside the full interval by restriction. Then we give an obstruction to retaining the same growing threshold when replacing a cover by a single support. It works for every exponent $0<\delta<1$ on induced sets of size $n^{1-o(1)}$.

## 1. Packing and weighting the traces

Put $b=2^{k-1}-k$, $u=k-1$ and define
$$
 L(o,t)=2^{\min(o,t)}\sum_{j=0}^{\min(o,t)}
    \binom oj b^{o-j}(u/2)^j,\qquad
 D(m,t)=\sum_{o=0}^m\binom mo k^{m-o} L(o,t).
$$
If $a$ sites are isolated and $v=|V|$, then
$$
 2^a\prod_{d:m_d>0} D(m_d,t)
 \ \le\ C_t(V)\ \le\
 (2+v\ln 3)2^a \prod_{d:m_d>0}(m_d+1)D(m_d,t).
 \tag{1}
$$
With many steps, the two products can differ by more than a polynomial. For one step the factor is at most quadratic in $v$.

Each progression is a block with $2^k-1$ possible words (proper subsets). The $k$ words of size $k-1$ are closed. All others are open, since every site in the block can be inserted individually. In the open words the parity class of size congruent to $k-1$ modulo two has $b$ words. Call it the smaller side. The other side has $b+u$ words. Flipping the first coordinate of each smaller-side word matches it to a distinct larger-side word, since the original size is at most $k-3$. This partitions the open words into $b$ pairs and $u$ unmatched words.

**Lower certificate.** For a given step with $m$ blocks, select $o$ open positions, and prescribe each of the $m-o$ closed words by testing its $k-1$ ones. A fully tested block prescribes any one word. A matched pair can be prescribed as a pair by testing the other $k-1$ coordinates. Choose $j\le\min(o,t)$ open positions for unmatched words, each fully tested, and specify a matched pair at the rest. Fully test a deterministic $\min(o-j,t-j)$ of those pair positions, taking both choices independently to form distinct tests. This uses at most $t$ whole blocks and yields
$$
 \binom oj u^j b^{o-j}2^{\min(o-j,t-j)}
$$
disjoint nonempty fibers for those fixed open positions and closed words. Different choices in the initial partition of the words never overlap. Summing and taking products over steps, also specifying all isolated bits, proves the lower bound. On $[n]$ the very same tests still have disjoint fibers, since a realizing row must restrict to one on $V$.

**Upper certificate.** It suffices to test each block either fully or on exactly $k-1$ sites. Any weaker trace extends to one of these by zeros. A partial fiber in a block is a singleton closed word or a pair differing on the omitted bit. If a pair admits a closed word we may insist on that word. Otherwise the pair consists of an open word of each parity.

Fix again the $o$ open positions and the other closed words. With $0<q\le1/2$ assign each open word weight $1-q$ on the smaller side and $q$ on the larger side. Give a row in these positions the product of its weights times $q^{-\min(o,t)}$. Any required open pair has weight sum one, and any prescribed open word has weight at least $q$. Thus each remaining test receives total weight at least one, since only whole blocks prescribe an open word. The total cost for these positions is
$$
 q^{-\min(o,t)}(b+uq)^o.
$$
It is at most $(o+1)L(o,t)$ for a suitable $q$. Indeed if $t\ge o$ take $q=1/2$, and if $t=0<o$ take the limit $q\downarrow0$. Otherwise take $q=1/2$ if a largest term of the expansion of $(b+u/2)^o$ has index at most $t$. This term after scaling is counted by $L(o,t)$. In the remaining case take $q=bt/(u(o-t))$. It is below $1/2$ because the term $t+1$ exceeds term $t$ at $1/2$. Consecutive term ratios at this choice make term $t$ a largest one. After scaling this term is $\binom ot b^{o-t}u^t$, included in $L(o,t)$. In every case bounding the sum by $o+1$ times a largest term suffices.

Sum these weights over the open positions and closed words, take products over steps, and give every assignment on the isolates unit weight. Each test receives at least one. Rounding the fractional cover as in [Section 1 of the weighted proof](weighted-traces.md) proves (1).

## 2. Why using only one support can fail at a growing threshold

Fix $0<\delta<1$, $p=1-k/(2^k-1)$ and $p<\alpha<1$. For every sufficiently large $n$ put $t=\lfloor n^\delta\rfloor$, $m=\lceil t/\alpha\rceil$. There is an induced $V$ with $g=n^{1-\delta-o(1)}$ distinct steps, exactly $m$ disjoint blocks per step, all blocks mutually disjoint and no other sites or progressions. Here
$$
 \frac{C_t(V)}{F(V)}\longrightarrow1,\qquad
 \frac{\max_{S\subseteq V:\ e_d(S)\le t\ \forall d}\log_2 F(S)}{\log_2 F(V)}
 \longrightarrow
 \alpha+(1-\alpha)\frac{k-1}{\log_2(2^k-1)}<1.
 \tag{2}
$$
In fact the number of open blocks of each step is binomial with parameters $m,p$ for a uniform free row. The probability of exceeding $t$ is at most $\exp(-c m)$ by the binomial tail bound. A union bound over $g$ shows that almost every row has its own available set as an admissible support. Its trace there forces the row. For the other assertion each intact block contributes $\log_2(2^k-1)$ bits and each partial block at most $k-1$ bits, attained by omitting one site. The maximum is therefore $g[t\log_2(2^k-1)+(m-t)(k-1)]$.

**Realization.** For any fixed $k$ and large $R$ we can choose $R^{1-o(1)}$ integers in $[R]$ avoiding all nonconstant solutions of
$$
 i x+j y=(i+j)z,\qquad 1\le i,j\le k .
$$
Use the [sphere construction](counting-addendum.md) with $h=\lceil\sqrt{\ln R}\rceil$, digits $0,\ldots,B-1$ for $B=\lfloor R^{1/h}/(2k)\rfloor$, and base $2kB$. Choose the largest class of equal squared norm and shift by one. Its size is at least $B^h/(1+hB^2)$. This is at least $R\exp(-O_k(\sqrt{\ln R}))$ since $B\ge R^{1/h}/(4k)$ for large $R$. There are no carries in the equations and strict convexity gives $x=y=z$.

Choose $M=\lceil n^\delta\exp((\ln n)^{3/4})\rceil$ and take $m$ such integers $a\in[M]$ using the preceding size bound. Let $L=2M+1$, $P=\lfloor n/(10k^2 L)\rfloor$, $C=4kP$ and take a second such set of $g=P^{1-o(1)}$ integers $b'\in[P]$. Use the sites
$$
 a+L\big((h+1)b'+Ch\big),\qquad 0\le h<k.
$$
These are in $[n]$, and the low residue and separated ranges for $h$ give unique labels. Each $(a,b')$ gives a block of step $L(C+b')$.

In any progression the low digits form a progression by reduction modulo $L$ since their second differences have magnitude at most $2(M-1)<L$, hence are constant. The remaining high digits form a progression too. The second differences of $(h+1)b'$ have magnitude below $C$, so $h$ must form a progression. If $h$ is constant then $b'$ is constant, impossible for distinct sites. Otherwise the $k$ indices run from $0$ to $k-1$ in order or reverse order. The second differences of $(h+1)b'$ now give one of the displayed weighted equations at each consecutive triple. Thus $b'$ stays constant and we have exactly an intended block. This proves (2).

This is a limitation on the induced version of [single-support extraction](trace-compression.md). In this example almost every row is already forced. It does not violate the polynomial lower bound and makes no assertion about the frequency of these supports on full intervals.

## 3. A limitation of the adaptive lower certificate

On the very same example (2), any tree of [the adaptive construction, Section 1](adaptive-traces.md) must touch at least $h=g(m-t)$ different blocks on every path. Indeed it can omit from its terminal support only sites actually queried and answered zero. At each step at least $m-t$ blocks must lose a site.

For a uniform free row the block words are independent and uniform. When a block is first touched, the site queried there is occupied with probability $p_1=(2^{k-1}-1)/(2^k-1)$ and is an available zero with the same probability. This holds even conditional on the entire words of all previously touched blocks, since these determine which fresh block and which site are next. Consequently the expected number of positive answers is at least $p_1 h$.

Fix any common assignment of bits used in the disjoint-fiber construction of that note. On a new block the first site prevents retention with probability $p_1$, whether its assigned bit is zero or one. By successive conditioning the fraction retained is at most $(1-p_1)^h$. Averaging over the assignments gives the same upper bound for the normalized weight $\mathbb E 2^{-J}$. Thus even when $C_t(V)/F(V)\to1$, this specific certificate can lose exponentially in $|V|$ on induced systems.

The maximum fraction retained over trees and common assignments is exactly $(1-p_1)^h$. Use all zero bits. Query one site in each of $m-t$ predetermined blocks per step. Stop if all answers are zero and otherwise query every remaining site. Every row on the all-zero branch is retained, and any other row has a mismatched positive answer. This gives the stated fraction by independence. For the full-interval target one needs additional structure or a test rule that can omit unqueried sites based on the completed sample.

## 4. Exact optima for the mean certificate and query cost

For the same trees, write $P_+$ for the number of positive answers. Then
$$
 \sup_{\rm trees}\mathbb E 2^{-J}=f(k)^h,\qquad
 \inf_{\rm trees}\mathbb E P_+=h\,a(k),\qquad
 f(s)=\frac{1+2^{2-s}}{3},\quad a(s)=1-\frac{s}{2^s-1}.
$$
Call a block active until its first zero answer. At that time reveal its whole word for the analysis only. On any active block with $s$ sites unqueried the remaining word is an independent uniform proper subset of those sites, conditional on the history. Previous positive answers always contribute to $J$. A newly revealed zero has its contribution determined by the whole word.

After each query consider
$$
 2^{-J_{\rm so\ far}}\prod_{\rm active} f(s),\qquad
 P_{+,\rm so\ far}+\sum_{\rm active}a(s).
$$
A query on an inactive block can only decrease the first quantity and increase the second, allowing equality. On an active block with $s\ge2$ let $v=2^{s-1}-1$. There are $v$ positive words, $v$ words giving an available zero and one giving a blocked zero. The first two cases each incur a factor $1/2$ in $2^{-J}$, and only the positive answer keeps the block active. Direct substitution gives
$$
 f(s)=\frac{v f(s-1)/2+v/2+1}{2v+1},\qquad
 a(s)=\frac{v(1+a(s-1))}{2v+1}.
$$
Thus the conditional expectations then stay unchanged, also true for $s=1$ since $f(1)=1$ and $a(1)=0$.

Initially the quantities are $f(k)^{gm}$ and $gm\,a(k)$. At stopping, with at most $gt$ active blocks, the product of active factors is at least $f(k)^{gt}$ and the sum of active costs is at most $gt\,a(k)$. Iterating the conditional bounds gives both claimed inequalities. Equality holds by querying $m-t$ predetermined blocks per step up to their respective first zeros, leaving the other blocks untouched.
