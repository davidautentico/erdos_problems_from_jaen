# Exact pair information on overlapping windows near the square

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## 1. What is being tested?

A hit is an integer with a divisor in the open interval $(n,2n)$. Write $L=\log n$, $R=\log L$, $\rho=1/\log 2$, $\delta=1-\rho+\rho\log\rho$ and $H=\lceil L^C\rceil$, where $C>1+\delta$ is fixed. Let $I$ be any interval of $M\ge n^{2-1/1000}$ consecutive integer starts in $[n^2/2,n^2-H]$. In particular one may take the last $\lceil n^{2-1/1000}\rceil$ starts before the cutoff. Fix any positive integer $Q\le n^{1/1000}$.

We use a binary arithmetic sequence $B(z)$ on the inspected integers. It is defined in §2 and may depend on $Q$. Every 1 certifies a hit. For any binary sequence $b$ on these same integers put
$$
Y_b(x)=\sum_{i=1}^H b(x+i).
$$
For each class $a\bmod Q$ record **all** the integer sums
$$
\sum_{x\in I,\ x\equiv a\bmod Q} B(x+i),\qquad
\sum_{x\in I,\ x\equiv a\bmod Q} B(x+i)B(x+j),
\quad 1\le i<j\le H, \tag{1}
$$
including the single sum for $i=H$. This specifies every one-position and two-position frequency, including zeros. It also specifies the mean and variance of every linear combination of window positions in each class. For example $Q=\operatorname{lcm}(1,\ldots,\lfloor L/2000\rfloor)$ covers all smaller moduli up to $\lfloor L/2000\rfloor$ simultaneously, by the prime number theorem.

**Theorem.** Two binary sequences $b_+,b_-$ match (1) exactly. Each is a single sequence, so adjacent windows share their actual $H-1$ entries. All conclusions below hold simultaneously on every class modulo $Q$, on any nonempty union of classes and on $I$ itself. Let $m$ be the number of starts in that sample and $\lambda$ their common mean score. Write $V_b(t)$ for the variance of $Y_b$ under weights $e^{-tY_b}$.

* For the arithmetic sequence and both comparisons,
  $\lambda=H L^{-\delta+o(1)}$ and $V_b(0)\sim\lambda$. For each fixed $0<c<1$ the fraction with $Y_b\le c\lambda$ is $O_c(1/\lambda)$.
* For $b_+$ one has $V_{b_+}(t)=o(\lambda^2/\log m)$ uniformly for $0\le t\lambda\le\log m-(2C+5)R$. For each fixed $Q$ there is a choice of endpoints covering a $1-o(1)$ fraction of the upper half for which this holds for **all** $t\ge0$, with no zero scores.
* For $b_-$ the fraction of zero scores is $\asymp1/\lambda$. Its first crossing of $\lambda^2/(2\log m)$ occurs at
  $$
  t\lambda=\log\lambda-\log\log m+O(1)=(C-\delta-1+o(1))R. \tag{2}
  $$

Thus even exact pair information with overlap and location modulo $Q$ cannot by itself decide whether the logarithmic variance estimate holds. The sequences are not claimed to come from divisibility. This strengthens the [histogram obstruction](tilt-limit.md) and the [approximate erasure test](progressions.md) in different directions. It does not show that the arithmetic sequence crosses the threshold or that the original windows can be empty. We make no priority claim.

## 2. A binary arithmetic certificate

Use [Koch's prime selection](https://doi.org/10.5281/zenodo.25129874) as in [the fixed-moment argument](tilts.md). From the primes between $z_0=\exp(\exp(\sqrt R))$ and $y=n^{1/R^4}$ omit those dividing $Q$. Let $D$ be the product of the distinct remaining primes dividing the inspected integer $z$. Require $D$ to have exactly $s=\lfloor\rho R\rfloor$ prime factors. Count primes $p\mid z$ for which
$$
n<dp<2n\quad\text{for some }d\mid D,\qquad d<\sqrt D .
$$
Set $B(z)$ equal to this count, or zero if the pattern requirement fails. Two such primes $p,p'$ would give $Dpp'>n^2$ while $Dpp'\mid z\le n^2$, which is impossible. Here $p,p'>n/y^s>y$. This proves the binary assertion, with a unique prime per successful position.

Let $\beta$ be the **mean count** on a full common period. On that period the count need not be binary. We have
$$
\beta=L^{-\delta+o(1)}. \tag{3}
$$
Indeed in Koch's mass argument a positive proportion of the sampled prime lists are distinct and have a set of $2^s\exp(-o(R))$ divisors of $D$ separated by factors greater than two. Either at least half the set lies below $\sqrt D$ or reciprocation $d\mapsto D/d$ moves at least half below it, preserving separation. There is no equality since $D$ is squarefree and greater than 1. The disjoint prime intervals give the same lower exponent. The upper bound follows from the unrestricted selection. Removing primes of $Q$ changes the period mean by less than any inverse power of $L$, by Cauchy–Schwarz as in [§2 of the progression estimate](progressions.md).

For any fixed $A>0$, any class modulo $Q$ and any $i\ne j$ in $[1,H]$, the arithmetic sample has
$$
\mathbb E B(x+i)=\beta+O_A(L^{-A}),\qquad
\mathbb E B(x+i)B(x+j)=\beta^2+O_A(L^{-A}). \tag{4}
$$
Indeed its class has at least $n^{2-1/400}$ starts for large $n$. The [progression proof, §§2–3](progressions.md) applies with the reduced eligible sets. Its truncation majorant, coefficient bounds, modulus ranges and the comparison of distinct shifts are unchanged. Only the single-site mean has to be replaced. The bilinear input is [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). When using shorter intervals with step 1 in §6, keep the same omitted primes. The proof for step 1 allows these omissions directly.

Write $\mu=H\beta$. Thus $\lambda=\mu+O_A(L^{-A})$ and $V_B(0)=H\beta(1-\beta)+O_A(L^{-A})$ for every fixed $A$, by increasing precision in (4). In particular $\mu/L$ grows by a fixed positive power of $L$. Chebyshev proves the common sparse estimate for every sequence satisfying (1). For the true distinct count $N$ this also bounds $\Pr(N\le c\lambda)$ since $Y_B\le N$. The Bernoulli diagonal here is exact on the sample.

## 3. What needs to be matched

Let $J=I+[1,H]$ denote the full interval of inspected positions. Copy the first and last $H$ bits of $B$ verbatim. It suffices to realize the following integer targets on $J$, grouped by the residue of $z$ modulo $Q$:
$$
\sum_{z\in J} B(z),\qquad
\sum_{z,z+h\in J}B(z)B(z+h)\quad(1\le h<H).
\tag{5}
$$
Each sum in (1) uses a subinterval of left endpoints in the corresponding sum in (5). For a pair of distance $h$, the removed products lie entirely in the copied ends since the last removed position on the left, including its partner, is before the first start plus $i+h\le H$ steps. The right end is analogous. Thus exact (5) with the copied ends suffices. By (4) the targets differ from the corresponding numbers of sites times $\beta$ or $\beta^2$ by $O_A((M/Q)L^{-A}+H)$ for any fixed $A$.

## 4. A supply of independent integer corrections

Choose a prime $P\in(6H,12H)$ coprime to $Q$. This is possible by the prime number theorem since $\log Q=O(L)=o(H)$. Split the interior of $J$ into consecutive groups of $2QP$ bits, with fewer than $2QP$ leftover bits. Each group consists of two halves of $Q$ tiles of length $P$. The start residues of the $Q$ tiles of either half run through all residues modulo $Q$. Corresponding tiles in the two halves start at distance $QP$. Use the first half of the groups, rounded down, for corrections. Write $G\asymp M/(QP)$ for their number.

Cycle these groups through the $H$ types $0,1,\ldots,H-1$. In each tile put a distinguished site at offset $2H$ from the beginning. In type $h>0$ distinguish also the site $h$ places later. Both are farther than $H-1$ from the ends.

Fill each first-half tile with independent Bernoulli bits of mean $\beta$. Copy it to its partner, resampling only the distinguished sites independently. Use independent random choices for different tile pairs. Every pair of sites at distance less than $H$ has independent bits since identical random variables can occur only at distance $QP$. For each residue of the distinguished left site and each type there are $\asymp G/H$ candidate tile pairs.

* In type 0, changing the first distinguished bit from 0 to 1 or vice versa changes that residue's singleton target by one. It can change at most $2(H-1)$ individual pair products by one each, at most two per target if both neighbors contribute to the same residue and distance.
* In type $h>0$, change the two distinguished pairs of bits from $(10,01)$ to $(00,11)$, or vice versa. This changes exactly one pair target, the one at distance $h$ and the specified residue, by $+1$ or $-1$. The singleton changes cancel. Every other affected pair has one distinguished bit and an unchanged neighbor. The corresponding neighbors agree and have the same residues, so these changes also cancel. The two tiles are distinct and no affected pair crosses a tile edge.

These operations are available in both directions. Each needed orientation has probability at least a constant times $\beta^2$, including the two four-bit configurations, each of probability $\beta^2(1-\beta)^2$.

Call a tile regular if every subinterval of length $l$ in it has sum within
$$
T=\sqrt{\mu}\,R^2
$$
of $l\beta$. For an independent tile the failure probability is smaller than every inverse power of $L$ by the Bernoulli exponential tail bound $2\exp(-T^2/(2(P\beta+T)))$ and a union bound over $O(P^2)$ intervals. Both tiles in a correction pair individually have that law. Declare both unusable if either fails and replace both by regular deterministic tiles, for example differences of successive $\lfloor j\beta\rfloor$. The replacements affect each local expectation by less than every inverse power of $L$. Each orientation still has probability $\gg\beta^2$ of being usable. By independence and a binomial lower tail bound, with probability tending to one there are at least $c_0 G\beta^2/H$ usable pairs in each direction for every type and residue, for some constant $c_0>0$. There are at most $2QH$ such demands and $G\beta^2/H\ge n^{1.998-o(1)}$. All changes to a regular tile increase its maximum discrepancy by at most two.

## 5. Two ways to fill the rest

Use deterministic differences of floors in the leftover interval. In the remaining complete groups fill each tile independently.

For $b_+$ use independent Bernoulli bits inside each tile, replacing irregular tiles as in §4. For $b_-$ use a different law. Put $v=P\beta$, $w=v+1-\beta$, $a=\lfloor w\rfloor$ and $\theta=w-a$. Draw the tile count $K$ with
$$
\Pr(K=a)=v(1-\theta)/a,\qquad
\Pr(K=a+1)=v\theta/(a+1)
$$
and put the remaining probability at zero. This last probability equals
$$
1-\frac v w-\frac{v\theta(1-\theta)}{a(a+1)w}
\sim 1/v,
$$
so it is positive for large $n$. Given $K$, distribute the ones uniformly over $K$ distinct sites. Then $\mathbb E K=v$ and $\mathbb E K^2=vw$, giving exactly the desired one- and two-site expectations $\beta,\beta^2$. No replacements are made on these tiles.

Each complete group of this second part has $2(P-H+1)$ prospective starts per class whose windows fit within one tile, since each tile offset represents each class once per half. For $b_-$ such windows have probability at least a constant times $1/\mu$ of lying in an all-zero tile. Consequently every class has expected count $\gg M/(Q\mu)$ of these windows. They will be untouched by corrections.

Here are simultaneous concentration details for both constructions. All full groups are independent. Changing a group alters each count in (5) on any one residue, or the number of specified zero windows in that class, by $O(P+H)$, by extending its interval by $H$ at each end and counting sites in one residue. The bounded differences inequality therefore bounds the probability of deviation at least $G^{2/3}P$ for each count by $2\exp(-c_1 G^{1/3})$. A union bound over all $O(QH)$ counts and the reserve conditions in §4 leaves positive probability of success. Equivalently, the deviation inequality follows by exposing whole groups successively and applying the exponential moment bound for a bounded martingale difference.

Apart from the copied ends, remainder and windows touching them, each pair or singleton has expectation equal to its model value up to errors smaller than every inverse power of $L$. The excluded pieces cost $O(P+H)$ per residue. Combined with §3 and the concentration estimate, every discrepancy from the integer targets is at most $(M/Q)L^{-A}$ simultaneously for any prescribed fixed $A$ and sufficiently large $n$. When correcting all classes together, we must avoid paying a factor of $Q$ for the singleton changes.

First correct all singleton counts using type 0. For a fixed left residue $u$ and distance $h$ only flips in residues $u$ or $u+h\bmod Q$ can affect that pair count. Each such flip costs at most two. Thus its error after this step is at most five times the starting maximum error, with no factor of $Q$. Take, for instance, $A=10C+10$. The available $c_0G\beta^2/H$ in each direction exceeds this bound. Correct each pair count separately using its reserved type. All counts are integers, so the unit operations suffice. This proves exact matching and retains the lower bound on untouched zero windows for $b_-$. The upper bound on zeros follows from Chebyshev.

## 6. Variance under the tilt

For $b_+$ any window avoiding the copied ends has count $\mu+O(T+1)$ by regularity since it meets at most two tiles or a tile and the remainder. For any sample the exceptional fraction is $O(H/m)$ because the ends have total length $O(H)$. Jensen bounds the tilted mass there by $O(H e^{t\lambda}/m)$. Their contribution to the second moment about $\lambda$ is $O(H^3 e^{t\lambda}/m)=o(\lambda^2/\log m)$ in the range of the theorem. The other windows cost $O(T^2+1)=o(\lambda^2/\log m)$ since $\mu/L$ grows by a power of $L$.

One can choose both ends regular. In each of two strips of $\lceil n^{2-1/1000}\rceil$ starts at opposite ends of $[n^2/2,n^2-H]$, average the original sequence over a uniformly chosen start. By (4) with step 1 every subinterval of $l\le H$ positions in its window has expected squared discrepancy about $l\beta$ of order $O(l\beta)$. Partition the offsets by dyadic intervals, padding to the next power of two by zero discrepancies. Every prefix is a union of $O(\log H)$ such intervals. Cauchy–Schwarz and summation over the dyadic tree bound the expected squared maximum prefix discrepancy by $O(\mu\log^2 H)$. Thus some window in each strip has every subinterval discrepancy $O(\sqrt\mu\log H)\le T$. Choose these windows as the first and last windows, and take $I$ between their starts inclusively. Even a window meeting a tile, a short remainder and a copied end has discrepancy at most $3T+O(1)$. There are now no exceptional windows and the estimate holds at all tilts.

For $b_-$ and indeed any matching sequence, let $u=t\lambda$. Centering at $\lambda$ and using Jensen gives $V_b(t)\le e^u V_b(0)$. This proves the lower bound on the first crossing in (2). For the upper bound put $u=\log\lambda-\log\log m+D$ with $D$ a large fixed constant. Set $X=1-Y_b/\lambda\le1$. Taylor's integral remainder gives
$$
e^{uX}\le1+uX+(e^u-1-u)X^2.
$$
Since $\mathbb E X=0$ and $\mathbb E X^2\sim1/\lambda$, the centered normalizing expectation is $1+O_D(1/\log m)$. The tilted zero mass for $b_-$ is therefore at least $c_2 e^D/\log m$ with a fixed $c_2>0$. The tilted mass with $Y_b\ge\lambda/2$ tends to one by the same Jensen and Chebyshev bound $O(e^u/\lambda)$ on its complement. Two independent tilted draws, one from each set, give variance at least $(1-o(1))c_2 e^D\lambda^2/(4\log m)$. Choosing $D$ large and using continuity proves (2). This completes the proof.

## 7. Exact correlations on a much longer interval of lags

The number of measured offsets can substantially exceed the length tested under the tilt. The following extension uses a suggestion from an adversarial reviewer. Let $W$ have one of the following values.

1. For the binary certificate of §2 take $W=\lceil\exp(R^2)\rceil$, still with $C>1+\delta$.
2. For $B$ the indicator of a prime divisor in $(n,2n)$ take $C>2$ and $W=\lfloor n^{1/2500}\rfloor$. Here $\beta=\sum_{n<p<2n}1/p\sim(\log 2)/L$ and the mean is $\lambda\sim H\beta$.

Use the same $M,Q$ hypotheses, with $I\subset[n^2/2,n^2-W]$. Both comparisons can be made to agree with the arithmetic sequence in **every integer sum in (1) through offsets $W$**, still testing $Y_b$ of length $H$. For $b_+$ the variance bound holds through $t\lambda\le\log m-\log W-(2C+5)R$. For $b_-$ the zero fraction remains $\asymp1/\lambda$ and the first crossing is still at $\log\lambda-\log\log m+O(1)$. These statements hold on every nonempty union of classes. We make no all-tilts claim here for $b_+$. No conclusions at window length $W$ are needed.

### Accuracy of the arithmetic targets

In case 1 we have (4) for all these offsets with error $O(W^{-5})$. Indeed $W<z_0$ eventually. Use an even truncation order $K\asymp R^2$ in [the transfer proof](progressions.md) with sufficiently large constant. The exponential moment argument there bounds the truncation error in a fixed probability norm by $\exp(O(R)-cK)$ for a fixed $c>0$ (use $\mathbf1_{w\ge K}\le 2^{w-K}$ before taking the norm). Still $y^{s+K}=n^{o(1)}$, the coefficients are $n^{o(1)}$, and $|fa|\le n^{1/250}W=n^{1/250+o(1)}$ in the bilinear estimate for frequency $f$ and shift difference $a$. The period comparison error for two shifts is $O(z_0^{-1/2})=o(W^{-5})$, using the same two-shift coupling, since no small prime in the selection can divide their difference. All bounds are per pair.

In case 2 the indicator on inspected integers is the sum of prime divisibilities by size. The same progression proof needs no truncation. No candidate prime divides a nonzero shift difference, and $|fa|\le n^{1/250}W$ is smaller than the product of the two modulus scales. The uniform error is $O(n^{-7/5000})$ by the two exponents in [the projection estimate](projected.md). Omitting the same prime from a distinct pair on the period costs $O(1/n)$. Thus in either case the error $\xi$ in each normalized target is $o(\beta^2/W^2)$.

### Making regular tiles with exact pair probabilities

In case 2 replacing every irregular tile naively would require a power saving. Instead we construct a law on strings of length $H$ with one-site means $\beta$, pair means $\beta^2$ for distinct sites and discrepancy at most $T$ on every subinterval. Under the independent law define $Z_i=(b_i-\beta)/\sqrt{\beta(1-\beta)}$. The vector $v$ with entries $1,Z_i,Z_iZ_j$ for $i<j$ (all singleton entries included) has orthonormal coordinates in the probability inner product. Its length and maximum entries are $L^{O(1)}$. If $E$ denotes regularity, $\Pr(E^c)$ is smaller than every inverse power of $L$ by §4, so
$$
K=\mathbb E[\mathbf1_E vv^\top]=\mathrm{Id}+O_A(L^{-A})
$$
in operator norm for any fixed $A$. Let $e_0$ be the constant coordinate vector. Reweight by $\mathbf1_E v^\top K^{-1}e_0$. On $E$ the scalar factor equals $1+o(1)$ uniformly, so the resulting measure is nonnegative. Its vector mean equals $KK^{-1}e_0=e_0$, proving normalization and the two desired moments.

### Longer tiles and the correction budget

Replace $H$ by $W$ in §§3–5 only for the matching range, copied ends, correction types and geometry of the large tiles. Thus $J=I+[1,W]$, $6W<P<12W$ and $G\asymp M/(QP)$. The prime $P$ may be chosen as in §4. In a regular large tile concatenate independent strings of length $H$ from the preceding law, truncating the last one if needed. Every interval of length at most $H$ meets at most two such strings, so discrepancy is at most $2T$. For correction tiles sample this background once for both partners and overwrite their distinguished bits independently with fresh Bernoulli bits of mean $\beta$ in both tiles. This preserves the one- and two-site expectations within a tile. Different tiles have independent backgrounds except for the partners whose interiors are copied. For adjacent partners, two different copied indices still have pair mean $\beta^2$ by the background law. Equal copied indices are separated by $QP>W$. Thus all distinct pairs of distance less than $W$ have the required expectations away from the boundary and remainder. The trades add at most a constant to the discrepancy. No rejection of these large tiles is necessary.

For $b_-$ instead fill the noncorrection tiles by independent subtiles of lengths between $2H$ and $4H$ with the count law of §5, using the subtile length in place of $P$. Such a partition exists by dividing into pieces of length $2H$ and adding the remainder to the last piece. Use the same partition in every large tile. At least half the offsets start a window wholly inside one subtile. The count of eligible starts per class follows by the same permutation of residues over each half-group. Each such window has probability $\gg 1/\mu$ of being in a zero subtile.

Concentration still uses complete groups, now with $O(W)$ change per residue and $O(QW)$ target counts. The deviation $G^{2/3}P$ and the $O(W)$ end and remainder errors per class are $o(G\beta^2/W)$ since $G\gg n^{1.998}/W$ and $W\le n^{1/2500}$ eventually. The arithmetic error $O((M/Q)\xi)$ also satisfies this inequality by the bound on $\xi$. Thus the orientation supply $\gg G\beta^2/W$ suffices for exact correction. For $b_+$ the exceptional starts now number $O(W)$, so their tilted cost is $O(W H^2 e^{t\lambda}/m)$ and the asserted range follows. For $b_-$ apply the same crossing proof at length $H$.

## 8. Finite tests using all divisor hits

The [checker](../code/overlap.py) uses the **full** strict-divisor indicator in two finite examples. For each $(n,M,H,Q)$ it takes the last $M$ possible starts through $n^2-H$, and checks every sum (1) on an explicit comparison word, with the first and last $H$ bits copied. The comparison has one empty window. The arithmetic sample has none. For the pooled samples the checker certifies the following variances.

| $(n,M,H,Q)$ | Common mean | Upper bound on original variance for all positive bases | Comparison variance at base $1/3$ |
| --- | ---: | ---: | ---: |
| $(169,192,14,1)$ | $985/192$ | $6115/4022$ | $1328338053/358950916$ |
| $(216,120,8,2)$ | $27/8$ | $359/462$ | $3115533/1779556$ |

The bounds use [the two-draw identity](orders.md) and bracket $\lambda^2/(2\log M)$ strictly, since $4<\log M<6$. For $n=216$ the data match separately for even and odd starts. The comparison zero occurs at the even start 46576. On the 60 even starts alone, the original upper bound is $104/101$ and the comparison variance at $1/3$ is $129113/60516$. They bracket $(203/60)^2/(2\log60)$ by $3<\log60<5$. The odd class has no comparison zero.

[Simulated annealing](../code/search_overlap.cpp) found the candidates by swapping opposite bits within one residue class while decreasing a squared error objective with occasional uphill steps. The Python verification uses only integers and rational arithmetic. The search is unnecessary for verification. The examples demonstrate ambiguity for the actual hit data at these two sizes. The asymptotic statements concern the binary certificates only.
