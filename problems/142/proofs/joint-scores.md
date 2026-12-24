# Joint completion scores and the cost of a small maximum

David Rosa · 24 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $X$ be uniform on the $F=F([n])$ free sets, $H=\log F$, $r=r_k(n)$ and $\Delta=H-r$. A free set contains no increasing $k$-term progression. Steps range over positive integers $d$ with $(k-1)d<n$. Logs are binary except $\ln$. Use $O_h,D_h,K$ from the [joint degree theorem](joint-degrees.md). Write $M_{d,h}$ for the number of step-$d$ progressions contained in $O_h$, and $M_d=M_{d,0}$.

## 1. Scores over all steps

For primes $q\in[Q,2Q]$ with $Q=n/\exp(\sqrt{\ln n})$, use the [completion score](residue-ratios.md)
$$
 S_d=\frac1P\sum_q\sum_{V\bmod q}\log\min(2,R_{V,d}),\qquad
 R_{V,d}=\frac{F(A_U\cup B_{U,d})}{F(A_U)},
$$
where $P$ counts the primes, $U=X\setminus V$, $A_U$ consists of individually insertable sites of $V$ and $B_{U,d}$ restores blocked sites in $V$ whose insertion witnesses in $U$ all share a term other than the site and include a step-$d$ witness. The exterior has probability $F(A_U)/F$. Write $\widehat S_d$ for the uncapped version with $\log R_{V,d}$. All exteriors use the same $X$.

**Theorem.** For all sufficiently large $n$,
$$
 \mathbb E\sum_d S_d\le\mathbb E\sum_d\widehat S_d\le C_k H . \tag{1}
$$
More precisely let $A\subseteq[n]$ be any deterministic support, $t_d$ the number of step-$d$ progressions in $A$, $b=H-\log F(A)$, and
$$
 u=\max(1,b),\qquad f(u)=u\exp(C_k\sqrt{\ln(2H/u)}).
$$
Then with probability at least $2^{-b-1}$, simultaneously,
$$
 \sum_d (M_d-t_d)_+ +\sum_d(\widehat S_d-t_d)_+
 \ \le\ f(u)+k(k-1)n/P. \tag{2}
$$
Here $x_+=\max(x,0)$ and $n/P=\exp(O(\sqrt{\ln n}))$. In particular choosing a maximum free set gives a bound for the **sum** at probability $2^{-\Delta-1}$. A support with $b=O(\log n)$ and all $t_d\le n^{o(1)}$ would yield the requested polynomial fraction for all steps. The existence of such supports at every length is open. The term $b$ can be much larger than $\log n$ in our estimates.

## 2. Paying for false restorations only once

Let $Y_d$ be the set of sites satisfying the restoration rule relative to the full $X$, requiring a witness, and $N_d=|Y_d|$. For each $q,V$, charge one error for each $y\in B_{U,d}\setminus Y_d$. For a fixed $y$ with no common term across its witnesses in $X$, take a list of at most $k$ witnesses demonstrating this. Start with one witness and for each other term take a witness missing that term. To count an error one of these witnesses must disappear. It then lies entirely inside $V$, so its step is divisible by $q$, possible for at most one prime per witness since $Q^2>n$. Other sites cannot give errors since exterior witnesses are also full witnesses. At any one prime a restored site has at most $k-1$ step labels by the distance to a common term. Thus
$$
 S_d\le\widehat S_d\le N_d+e_d',\qquad
 e_d'\ge0,\quad\sum_d e_d'\le k(k-1)n/P . \tag{3}
$$
Indeed deleting restored sites gives $\log R_{V,d}\le|B_{U,d}|$, and $e_d'$ is the error count divided by $P$.

Every $y\in Y_d$ has at most $K=\binom k2$ witnesses by common pair incidence. A designated step-$d$ witness lies in $O_K$ and identifies $y$ as its only missing term. Hence $N_d\le M_{d,K}$. Sum and apply (1) of the joint degree theorem at $j=1$. The prime number theorem gives $P\asymp Q/\ln n$, and $n/P=o(H)$ by the [digit bound](counting-addendum.md). This proves (1).

## 3. Biasing the sample toward a support

Use weights $w_x=1$ on $A$, $1/2$ elsewhere. Write $\mu$ for the resulting law from the joint degree theorem, $Z$ for its normalizing sum, $W=|X\setminus A|$. Since $Z\ge F(A)$,
$$
 \mu(X)/\Pr(X)\le 2^b,\qquad
 \mathbb E_\mu W\le\log\mathbb E_\mu 2^W=\log(F/Z)\le b.
$$
Here $\Pr(X)$ denotes the original mass of the row. Pairing present and available absent sites gives $\mathbb E_\mu|O_0\setminus A|=3\mathbb E_\mu W$.

For $y\in O_K\setminus A$ delete one occupied site other than $y$ from each insertion witness, giving $Y$. The site $y$ lies in $O_0(Y)\setminus A$ and all used witnesses lie in $O_0(Y)$. The original row is recovered by listing at most $K$ such witnesses and the erased position in each. The weight only increases upon deletion. Consequently
$$
 \mathbb E_\mu|O_K\setminus A|\le
 \mathbb E_\mu\sum_{y\in O_0\setminus A}(1+kD_0(y))^K
 \le u\exp(C\sqrt{\ln(2H/u)}).
$$
For the last inequality use Hölder of order $j=\max(2,\lceil\sqrt{\ln(2H/u)}\rceil)$ on the joint space of sites and rows. The measure of the selected sites is at most $3u$, and the integral of the $j$th power on $O_0$ is at most $H\exp(C j^2)$ by the joint degree theorem and $\mathbb E_\mu|O_0|\le3H$. Repeating Hölder with the same order gives
$$
 \mathbb E_\mu\sum_{y\in O_K\setminus A}D_K(y)\le u\exp(C'\sqrt{\ln(2H/u)}).
$$
Each progression in $O_K$ outside the list of internal progressions in $A$ uses at least one of these sites. The left side of (2) is therefore at most twice this degree sum before taking expectation, plus the error in (3). Apply Markov to the degree sum, enlarge $C_k$ and transfer the event of $\mu$-probability at least half to the original law. This proves (2).

## 4. A criterion at all lengths

There is a version using only classes of bounded size. Define $S_d^*$ by the same capped formula with $Q^*=n/(2k)$ and $P^*$ primes in $[Q^*,2Q^*]$. All such primes exceed $k$ for large $n$. Along any sequence tending to infinity the following are equivalent.

1. $H\sim r$.
2. With probability at least $2^{-o(H)}$ the sum $\sum_d M_d$ is $o(H)$.
3. With probability at least $2^{-o(H)}$ the sum $\sum_d S_d^*$ is $o(H)$.

Thresholds denoted $o(H)$ are deterministic sequences. In fact (1) of this list implies the two small sums and $\sum_d\widehat S_d=o(H)$ on a common event of probability at least $2^{-\Delta-1}$. Apply Section 3 with a maximum free $A$ and use (3) for both prime ranges. The same degree sum controls all three. Here $u=o(H)$ implies $f(u)=o(H)$ and $n/P^*=O_k(\ln n)$.

For the converse from 2 use [the exponential lower tail, (1)](exponential-plateau.md). A fixed fractional deficit forces a disjoint family of at least $cH$ available progressions except on mass $2^{-cH}$. For 3, each $y\in Y_d$ occurs in $B_{U,d}$ at every prime except possibly one dividing $d$. In each class $|V|\le2k$, a nonempty restoration adds at least one subset, so its capped log ratio is at least $\log(1+2^{-2k})$. Hence $S_d^*\ge c_k N_d$ by counting at most $2k$ sites per contributing class. Under a fixed fractional deficit, [the simultaneous switches argument, Sections 2–3](switches.md) gives at least $cH$ distinct blocked sites with a common other term for each site's witnesses, except on mass at most $2^{-cH}$. Each contributes to some $N_d$. This proves the equivalence. The bounded-size choice prevents losing many sites in a single cap. We do not infer the converse for the original capped sum from this proof.

## 5. What follows for isolated pairs

Independently of $X$, hide sites independently with probability $p$. As in [the restriction rule](hidden-pairs.md), remove progressions meeting visible zeros and erase visible ones. Force singleton sites to zero and remove all constraints meeting those sites. Let $\mathcal C$ be the event that **no constraint remains**. Equivalently, the conditional completions on the unforced hidden sites form a full cube. This implies zero isolated pairs at every step.

There are constants $c_k,C_k>0$ such that at every sufficiently large length
$$
 \Pr(\mathcal C)\ge \exp(-C_k p^2H)\qquad(0\le p\le c_k\exp(-C_k\sqrt{\ln(n/H)})). \tag{4}
$$
Thus $p^2H=O(\ln n)$ gives at least inverse polynomial probability, including the endpoint order $\sqrt{\ln n/H}$. This is stronger than asking for bounded repetition at those rates. For a fixed fractional deficit $\Delta\ge\epsilon H$ there is a matching upper bound
$$
 \Pr(\mathcal C)\le \exp(-c_{k,\epsilon}p^2H)\qquad(0\le p\le1). \tag{5}
$$

For (4) fix $X$. Forbid hiding any pair on a progression in $O_0$. Write $R=(k-1)K$. For each blocked site $y$ with $m$ witnesses let $s=\lceil m/R\rceil$. Greedily choose $s$ witnesses disjoint off $y$, since at most $R$ witnesses meet each chosen one off $y$, including itself. Forbid hiding $y$ together with one other term from each of the chosen witnesses, for all $(k-1)^s$ choices of terms.

If all tests are avoided, each hidden blocked site still has a witness with all other terms visible ones, so it is forced out. Any surviving constraint would then come from a progression in $O_0$ with at least two hidden sites, impossible. Write $B_s$ for the number of blocked sites in group $s$. Each has a witness inside $O_{sR}$, so Section 4 of the joint degree proof gives
$$
 \mathbb E B_s\le\min(n,H\exp(C_k s^2)).
$$
The avoidance events are decreasing in independent mask bits, hence positively associated by conditioning on one bit at a time. For $p\le1/2$ multiply their probabilities and use $1-z\ge e^{-2z}$ for $0\le z\le1/2$. Averaging by Jensen gives
$$
 -\ln\Pr(\mathcal C)
 \le 2Kp^2\mathbb E\sum_d M_d
 +2\sum_{s\ge1}p^{s+1}(k-1)^s\mathbb E B_s .
$$
The first term and the $s=1$ term cost $O_k(p^2H)$. For $s\ge2$ use $\min(\ln(n/H),C_k s^2)\le s\sqrt{C_k\ln(n/H)}$. Since $s\le2(s-1)$, the remaining sum divided by $p^2H$ for $p>0$ is bounded by a geometric series with ratio at most $1/2$ in the stated range, upon choosing the constants. At zero the result is immediate. This proves (4).

For (5), [Section 6 of the restriction proof](hidden-pairs.md) gives at least $cH$ progressions in $O_0$ with exactly two missing terms except on mass $2^{-cH}$. We need disjoint missing pairs. In that proof the success patterns are prescribed on disjoint neighborhoods of the minimal residual constraints. Their two missing terms lie in those neighborhoods and all other terms of the chosen original labels are present. Thus the same proof gives $cH$ disjoint missing pairs. Hiding both missing terms leaves a surviving constraint, even if other terms are hidden too. Indeed any occupied hidden site or individually available hidden site survives singleton removal. Consequently the probability is at most $e^{-c p^2H}+2^{-cH}$, and for $p^2H\le1$ the failure probability is at least $(1-2^{-cH})(1-e^{-cp^2H})$. Together these imply (5) after reducing the constant, using the latter bound also on any fixed bounded range of $p^2H$.

**Remaining gap.** The range in (4) includes every fixed $p=n^{-a}$ with $0<a<1/2$ for large $n$, but then $p^2H=n^{1-2a-o(1)}$. Its exponential lower bound is far below the required polynomial fraction. At these rates it matters that distinct steps can each occur a few times. Bounding their total cannot rule out a large contribution at one step. Neither removal of all exceptional lengths nor the growth formula in Erdős #142 follows here.

## 6. The mean over the original law on almost all logarithmic scales

Let $G$ count subsets of $[n]$ with exactly one progression. Fix $\eta>0$. For all sufficiently large $n$ and any positive integer $m$ with $n/m\ge(1+\eta)\ln n$, let
$$
 A_m=\lceil n/m\rceil H(m)-H,\qquad v=\min(H,1+A_m).
$$
Here $H(m)=\log F([m])$. Then
$$
 G/F+\mathbb E\sum_d \widehat S_d
 \le v\exp(C_{k,\eta}\sqrt{\ln(2H/v)})+k(k-1)n/P . \tag{6}
$$
In particular **both terms on the left are $o(H)$ outside a set of logarithmic density zero**. This concerns the expectation over the original law, while the maximum-set argument in Section 3 controls the mass of a favorable event.

Indeed choose a minimum set $T$ hitting every progression in $O_0$, allowing occupied sites. By [the adaptive estimate, (1)](adaptive-traces.md), $\mathbb E |T|\le C_{k,\eta} A_m$. Hence $\mathbb E\sum_d M_d$ has the first bound on the right by (5) of the joint degree proof, using its first moment directly when $C_{k,\eta}v\ge H$. If the constant is taken at least one, in the other case apply (5) at $C_{k,\eta}v$ and enlarge the exponential constant.

For each $y\in Y_d$ remove one common other term $x$ from $X$. The designated witness is now available. The output and the progression determine the two missing sites, leaving only two orientations for $x,y$. Thus $\mathbb E\sum_d N_d\le 2\mathbb E\sum_d M_d$. Also $K G/F\le\mathbb E\sum_d M_d$ by deleting any pair of terms of the unique progression. Both deleted terms are individually available and the marked progression recovers them. Use (3) and absorb constants to obtain (6). The [dyadic argument, Section 3](run-charge.md) gives a choice of $m$ with $A_m=o(H)$ off a set of logarithmic density zero. Explicitly for $2^j\le n<2^{j+1}$ take $s=\lceil 3\log j\rceil$, $m=2^{j-s}$, and omit blocks where $b_{j+s}-b_{j-s}>j^{-1/4}$ for $b_i=-\ln(H(2^i)/2^i)$. These increments sum to $O_k(\sqrt J\log(2J))$ through $J$ by monotonicity and the digit bound. On retained blocks $1+A_m/H\le(1+j^{-3})(1+2j^{-3})\exp(j^{-1/4})$ by interval partitioning. On these lengths $v/H\to0$, proving the assertion.
