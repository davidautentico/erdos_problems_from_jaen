# Sparse windows under exponential reweighting in Erdős #693

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## 1. Statement

Fix an integer $k\ge2$. Put $L=\log n$, $R=\log L$, $\rho=1/\log 2$ and $\delta=1-\rho+\rho\log\rho$. Take $H=\lceil L^C\rceil$, $C>1+\delta$, and sample $x$ uniformly from a block of $M\asymp n^k$ consecutive starts in $[n,n^k]$. This includes the upper half of the quadratic range at $k=2$. Let $N$ count distinct integers among $x+1,\ldots,x+H$ having a divisor strictly between $n$ and $2n$. Write $m=\mathbb E N$. For any count $W$, a subscript $t,W$ means that the probabilities have been multiplied by $e^{-tW}$ and renormalized.

Set
$$
r=\max(1,\lfloor(k-1)/2\rfloor),\qquad d_*=\max(2,k-1).
$$
We use a nonnegative integer count $Y$ built from [Koch's large-prime construction](https://doi.org/10.5281/zenodo.25129874). On our block $Y\le kN$. Its mean is $\lambda=H L^{-\delta+o(1)}$. We obtain the following estimates.

* For any fixed $0<c<1$, $\Pr(N\le c\lambda/k)\ll_{k,c}\lambda^{-r}$, with constants also allowed to depend on $C$ and the block length comparison. In particular this bounds the fraction of empty starts. For $r>1$ it improves the logarithmic exponent of the second-moment bound for these lengths.
* For every $t\ge0$,
$$
\Pr_{t,N}(N\le c\lambda/k)\ll e^{tm}\lambda^{-r},\qquad
\mathbb E e^{-tN}\le e^{-tc\lambda/k}+O(\lambda^{-r}).
\tag{1}
$$
In the entire range $0\le tm\le r\log\lambda-\log L-\omega_n$ with $\omega_n\to\infty$ arbitrarily slowly, the contribution of this sparse set to the tilted variance of $N$ is $o(m^2/\log M)$. This assertion concerns the part of the variance on the sparse set.
* For $Y$ itself, the **whole** variance satisfies
$$
\operatorname{Var}_{t,Y}Y=o(\lambda^2/\log M)
\quad\text{uniformly for }0\le t\lambda\le r\log\lambda-\log L-\omega_n.
\tag{2}
$$

The [real variance criterion](orders.md) for $Y$ needs this control through $t\lambda=2\log M$. If successful it would force $Y>0$ at every start and therefore $N>0$. We reach order $\log\log n$ in this scaled variable, far short of order $\log n$. The companion [moment obstruction](tilt-limit.md) shows that the endpoint in (2) is essentially optimal for a method using only the first $d_*$ moments of $Y$, even if those moments are given exactly.

## 2. Source and score

We use the pattern and the mass estimate from the section “Selecting divisors by their large prime” in [B. L. Koch, *Waiting times and short correlations for integers with a divisor in an interval*](https://doi.org/10.5281/zenodo.25129874). We spell out the inputs to distinguish the changes for higher moments and tilts. Write
$$
z=\exp(\exp(\sqrt R)),\qquad y=n^{1/R^4},\qquad
\mathcal B=\{p\text{ prime}:z<p\le y\},\qquad s=\lfloor\rho R\rfloor.
$$
For a positive integer $a$ let $D(a)$ be the product of the distinct primes in $\mathcal B$ dividing $a$. If $D(a)$ does not have exactly $s$ prime factors set $F(a)=0$. Otherwise put $D=D(a)$ and let $F(a)$ count distinct primes $\ell\mid a$ such that $n<d\ell<2n$ for some $d\mid D$. Denote the set of eligible primes for this pattern by $\mathcal P_D$. Every such prime exceeds $n/y^s=n^{1-o(1)}$, so on $1\le a\le n^k+H$ at most $k$ can occur. Put $Y=\sum_{i=1}^H F(x+i)$.

Under uniform sampling over a common period, denoted by $*$, each candidate prime divides a single integer independently with probability $1/p$. Write $\alpha=\mathbb E_* F$. Koch's mass lemma gives $\alpha\ge L^{-\delta-o(1)}$. Briefly, the reciprocal prime sum over $\mathcal B$ is $T=R-o(R)$. When $s$ primes are sampled independently with weights $1/(pT)$, a positive proportion of the samples are distinct and their products have at least $2^s\exp(-o(R))$ divisors separated by factors greater than two. The disjoint prime intervals for these divisors supply reciprocal mass $L^{-o(1)}$. The patterns have total probability at least $L^{-1+o(1)}T^s/s!=L^{-\delta+o(1)}$. We use Koch's proof of the separated-divisor assertion.

For the reverse bound the probability of exactly $s$ primes is at most
$$
\prod_{p\in\mathcal B}(1-1/p)\frac{(\sum_{p\in\mathcal B}1/(p-1))^s}{s!}
=L^{-\delta+o(1)}.
$$
The sum of reciprocals of all primes from $n/y^s$ to $2n$ is bounded by Mertens' estimate. Conditional on $D$, the relevant large-prime count is a sum of independent Bernoulli variables of bounded total mean. Its fixed positive integer moments are bounded by a constant times that mean by expansion into falling factorials. Hence
$$
\alpha=L^{-\delta+o(1)},\qquad \mathbb E_* F^j\ll_j \alpha\quad(j\ge1\text{ fixed}).
\tag{3}
$$

## 3. Fixed mixed moments

We prove that for distinct shifts $1\le i_1,\ldots,i_b\le H$ and positive integer exponents $e_j$ with $\sum e_j\le d_*$,
$$
\mathbb E\prod_{j=1}^b F(x+i_j)^{e_j}
=\prod_{j=1}^b\mathbb E_*F^{e_j}+O_A(L^{-A})
\tag{4}
$$
for every fixed $A>0$, except for the single-shift square at $k=2$ which we handle separately.

**Independence comparison over a period.** For each prime involved, $p>H$, so it can select at most one shift. The distribution of its divisibility indicators at the $b$ shifts differs in total variation from independent Bernoulli indicators of parameter $1/p$ by $O_b(1/p^2)$, by expanding the probabilities of zero, one and several successes. The Chinese remainder theorem makes these vectors independent across primes. Coupling separately at each prime costs $O_b(1/z)$ in total variation. The two products have bounded second moments by Hölder and (3), so Cauchy–Schwarz gives an error $O_k(z^{-1/2})$, smaller than every inverse power of $L$.

**Transfer for $k\ge3$.** Truncate inclusion-exclusion as in Koch's proof, taking an even $K\asymp_{A,k} R$ with a sufficiently large constant. Let $w$ count primes in $\mathcal B$ dividing the argument and $V$ count prime divisors in $(n/y^s,2n)$. To form $P$ replace each exact-pattern indicator by
$$
\mathbf1_{D\mid a}
\sum_{\substack{J\subseteq\mathcal B,\ |J|\le K\\p\nmid D\ (p\in J)}}
(-1)^{|J|}\mathbf1_{\prod_{p\in J}p\mid a}.
$$
The alternating binomial identity gives $0\le P-F\le V4^w\mathbf1_{w>K}$. For any fixed $B_0>1$, on both the period and every indicated shifted block,
$$
\mathbb E B_0^w\ll\prod_{p\in\mathcal B}(1+(B_0-1)/p)\ll_{B_0} L^{B_0-1}.
$$
Expand over squarefree divisors and bound the count of multiples in the block by the count up to $n^k+H$, which is at most $(n^k+H)/d$ for each $d$. In the block $V\le k$ and over the period it is independent of $w$ with bounded fixed moments. Using $\mathbf1_{w>K}\le2^{w-K}$ shows that the $L^{2k}$ norm of $P-F$ is $O_A(L^{-A})$ after increasing the constant in $K$. The notation here denotes the probability norm. Hölder and telescoping therefore allow $P$ in place of $F$ in all products above with arbitrarily small logarithmic error.

Each term of $P$ is a divisibility test by one large prime times at most $s+K$ small primes, so its modulus is at most $2ny^{s+K}=n^{1+o(1)}$. Grouping by modulus gives coefficients bounded by $2^{s+K}=n^{o(1)}$ by counting allocations to the pattern. In the expanded product of $j=\sum e_i$ factors, each tuple of divisibilities is inconsistent or is one residue class modulo the lcm. Its probability differs from the period prediction by at most $1/M$ even with repeated shifts. Summed absolutely, the discrepancy is at most $n^{j-k+o(1)}$. Here $j\le d_*=k-1$, giving (4).

**Quadratic case.** For the first moment the same argument works. For two distinct shifts we use the transfer lemma of Koch, section “Transfer for nonzero shifts”. Here are the details for an arbitrary block as above. The moduli $d,e$ in $P$ have no prime factor $\le H$. If the congruences are consistent, their gcd divides the nonzero shift difference and so is one. Write $a=i_1-i_2$. With $m=x+i_1$ the conditions are $d\mid m$, $m\equiv a\pmod e$. Thus $m/(de)$ modulo one equals $a\bar d/e$ modulo one. A bar denotes an inverse. Partition $d,e$ into rectangles with side ratios at most $1+n^{-\eta}$, $\eta=1/1000$. There are at most $n^{2\eta+o(1)}$ rectangles, since both ranges are $n^{1+o(1)}$.

In each rectangle the endpoints of the real interval for $m/(de)$ vary by $O(n^{-\eta+o(1)})$ since $m\le n^2+H$. Freeze them at one pair. The number of integer translates of a phase in a fixed half-open interval differs from its length by the centered indicator of an arc. Moving an endpoint only affects the count on a boundary arc of the above size and changes the length by the same order. Split each coefficient vector into positive and negative parts. Apply weighted Erdős–Turán to the fixed and boundary arcs with cutoff $\lfloor n^\eta\rfloor$, using total absolute weight for the boundary lengths. For frequency $1\le h\le n^\eta$ the sum over coprime pairs has phase $ha\bar d/e$. By [Duke, Friedlander and Iwaniec, Theorem 2, (1.5)](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2) its modulus is at most
$$
O_\epsilon\left(\|u\|_2\|v\|_2(|ha|+DE)^{3/8}(D+E)^{11/48+\epsilon}\right)
$$
for the two weight vectors supported on dyadic scales $D,E$ and extended by zero. Negative signs use conjugation. This is at most $n^{2-1/48+\epsilon+o(1)}$ per rectangle. The sum of total absolute weights across rectangles is at most $n^{2+o(1)}$. After the harmonic frequency sum and division by $M$, the error is $O(n^{-\eta+o(1)}+n^{-1/48+2\eta+\epsilon+o(1)})$. Take $\epsilon=\eta$. This proves (4) for distinct shifts. We do not apply this estimate to the diagonal.

## 4. Centered moments and tilted control

Write $\sigma^2=\operatorname{Var}Y$. We have
$$
\lambda\sim H\alpha,\qquad \sigma^2\asymp\lambda,\qquad
\mathbb E\left(\frac{Y-\lambda}{\sigma}\right)^j
=\mathbb E Z^j+o(1)\quad(0\le j\le d_*),
\tag{5}
$$
where $j$ is an integer and $Z$ is standard normal. At $k=2$ only $j\le2$ is required. The off-diagonal covariances are negligible by (4). On the diagonal $F\le F^2\le kF$ on the block since $F$ is integer-valued. This gives the two-sided variance estimate directly.

For $k\ge3$, (4) transfers all moments through $d_*$ to the sum of $H$ independent copies of the one-site period variable, with errors smaller than any inverse power of $L$, since $H$ is polylogarithmic. This remains true after centering since the means differ by such an error. For independent copies the single-site variance is comparable to $\alpha$ by integrality and (3), and centered absolute moments of every fixed positive integer order are $O_j(\alpha)$. In the expansion of a centered moment, a singleton index gives zero. Terms with $b$ distinct indices total $O_j((H\alpha)^b)$. After normalization only pair partitions for even $j$ survive, each contributing $1+o(1)$. This gives exactly the Gaussian moments in (5), without claiming convergence in distribution from a fixed number of moments.

In particular $\mathbb E|Y-\lambda|^{2r}\ll\lambda^r$. If $N\le c\lambda/k$, then $Y\le c\lambda$, proving the sparse count bound by Markov's inequality. Splitting at this cutoff and using $\mathbb E e^{-tN}\ge e^{-tm}$ proves (1). On that sparse event $N\le m$, and the weighted mean is at most $m$ by nonpositive covariance with the decreasing weight. Thus the contribution to variance, using squared deviations about the tilted mean, is at most $m^2$ times the tilted probability. This proves the claimed uniform estimate.

For the whole variance of $Y$, write $u=t\lambda$. By minimizing over the centering constant and using Jensen in the denominator,
$$
\frac{\operatorname{Var}_{t,Y}Y}{\lambda^2}\le
\mathbb E\left[\left(\frac{Y-\lambda}{\lambda}\right)^2 e^{t(\lambda-Y)}\right].
$$
The part where $Y\ge\lambda$ costs $O(1/\lambda)$. On the other part write $v=1-Y/\lambda$. For $v\le1/(1+u)$ the cost is again $O(1/\lambda)$. On $[1/(1+u),1]$, $e^{uv}v^{2-2r}$ is log-convex and therefore bounded by the maximum of its endpoint values. Using the $2r$-th moment gives, for every $u\ge0$,
$$
\frac{\operatorname{Var}_{t,Y}Y}{\lambda^2}
\ll \lambda^{-1}+\lambda^{-r}\big((1+u)^{2r-2}+e^u\big).
\tag{6}
$$
Since $\lambda=L^{C-\delta+o(1)}$ grows faster than $L$ by a fixed power, (6) proves (2). In the same range the separated pairs in the [pair test](orders.md) for $Y$ contribute at most the whole variance by nonnegativity. For $N$ we have only controlled the very sparse part. Weighting by $N$ and weighting by $Y$ give different measures.

## 5. What a full period can do

There is a stronger estimate in the period model for **distinct hits**. Put $I_i=\mathbf1_{F(x+i)>0}$ and $\beta=\mathbb E_* I_i\asymp\alpha$ by (3) and Cauchy–Schwarz. In an independent copy model where each shift receives its own prime indicators, the $I_i$ are independent. Only primes used by $F$ enter the likelihood ratio, all larger than $H$. For the comparison, such a prime can select at most one shift in the period model. Its local likelihood ratio relative to the independent model is zero on multiple selections. For a prime selecting no shift the ratio is $(1-H/p)/(1-1/p)^H\le1$, whereas for a prime selecting one shift it is $(1-1/p)^{1-H}$. There is no deterministic bound of order $H$ on the number of primes selecting shifts. Instead we use the second moment bound
$$
\mathbb E_{\rm ind}\mathcal L^2\le\exp(O(H^2/z)),
$$
where $\mathcal L$ is the joint probability ratio of the period law to the independent law. Indeed the local second moment equals the expectation of the local ratio under the period law. It is at most $1+(H/p)((1-1/p)^{1-H}-1)=1+O(H^2/p^2)$, and the factors multiply. Since $N\ge\sum I_i$ even on a period, Cauchy–Schwarz gives
$$
\mathbb E_*e^{-tN}\le
\exp\left(O(H^2/z)-\tfrac12 H\beta(1-e^{-2t})\right).
$$
For fixed $t>0$ this is smaller than every inverse power of $n$. An additive transfer error of size $O(L^{-A})$ for each fixed $A$ would still be insufficient to exclude one empty start. The step from this period estimate to a polynomial interval is precisely where arithmetic information beyond fixed moments is needed.

## 6. A uniform period comparison and why global change of measure fails

The preceding estimate can be sharpened for $Y$ itself. For every $t\ge0$, including the limiting test at $t=+\infty$,
$$
\mathbb E_* e^{-tY}=(1+O(H^2/z))(\mathbb E_* e^{-tF})^H. \tag{7}
$$
This is a relative comparison even when the expectation is extremely small. To prove it, tilt the independent model from §5 by $e^{-tY}$. The shifts remain independent, and each shifted prime configuration has density at most $1/(1-\beta)\le2$ relative to its original one-site law. The ratio in (7) is the expectation of $\mathcal L$ under this tilted independent model.

The probability that two shifts select a common prime is at most $4\binom H2\sum_{p>z}1/p^2=O(H^2/z)$. Outside that event the likelihood ratio is at least $\exp(-O(H^2/z))$, by multiplying the local no-selection ratios and using that single-selection ratios exceed one. For the upper estimate let $B_i$ be the product of $(1-1/p)^{1-H}$ over all primes selected at site $i$ among those used by $F$. Pointwise $\mathcal L\le\prod_i B_i$. Before tilting, the one-site mean of $B_i$ is
$$
\prod_p(1+((1-1/p)^{1-H}-1)/p)=1+O(H/z).
$$
Since $B_i-1\ge0$, after tilting its excess over one increases by at most a factor two. Multiplying over independent sites proves (7). The argument also applies with $F$ replaced by its positive indicator. In particular with $E=\{Y=0\}$ we get $\Pr_*(E)=(1+O(H^2/z))(1-\beta)^H$.

**Obstruction.** Even on the upper half of the quadratic range, Hölder's inequality alone cannot transfer this small empty-score probability using a global norm of the density on the binary vectors $(I_1,\ldots,I_H)$. In fact its bound exceeds one for every conjugate pair with density exponent $q>1$, including infinity, for all sufficiently large $n$.

Let $P$ denote the period law on the vectors and $Q$ the finite-block law. We have $Q\ll P$ by periodicity. Put $D=dQ/dP$. Under $Q$ the set $A$ of observed vectors with at least $\lambda/(2k)$ ones has probability $1-o(1)$ by (5), since $Y\le k\sum I_i$. For any fixed subset of $j$ shifts, Cauchy–Schwarz as in §5 bounds the period probability that all have $I_i=1$ by $\exp(O(H^2/z))\beta^{j/2}$. The set $A$ contains at most $M$ vectors. Therefore
$$
P(A)\le M\exp(O(H^2/z))\beta^{\lambda/(4k)}
\le \exp(-c_k\lambda R)
$$
for some $c_k>0$, using $\lambda\gg L^{1+\epsilon}$ for some $\epsilon>0$. By the log-sum inequality on $A$ and its complement,
$$
\mathbb E_Q\log D\ge Q(A)\log(1/P(A))-\log 2\gg_k\lambda R.
$$
But $-\log P(E)=O(\lambda)$ by (7). Jensen gives $\log\|D\|_{L^q(P)}\ge (1-1/q)\mathbb E_Q\log D$ since $\mathbb E_P D^q=\mathbb E_Q D^{q-1}$, with the endpoint by a limit. Thus the product
$$
\|D\|_{L^q(P)}P(E)^{1-1/q}
$$
is strictly larger than one. The failure concerns this transfer via the full binary vector. Conditioning on a smaller statistic or exploiting an estimate specific to $E$ is not excluded. In particular $E$ is the absence of the selected witnesses and can include genuine hits by other divisors.

## 7. Pairs with a very sparse member

We can also isolate the contribution originally requested in the [pair experiment](orders.md) when **at least one** member of the pair is very sparse. The upper bound for pairs in [Koch, Theorem 1](https://doi.org/10.5281/zenodo.25129874) gives
$$
\mathbb E N^2\le m+H^2 L^{-2\delta+o(1)}=m^2 L^{o(1)}.
$$
Indeed expand over distinct shifts, use the fixed polylogarithmic shift range in that theorem and bound the count on our block by the count on $[1,n^k]$ plus at most $H$ extra starts per shift pair. Also $m\ge\lambda/k$. Since $N^2$ is increasing, $\mathbb E_{t,N}N^2\le \mathbb E N^2$ for all $t\ge0$.

Draw two counts $N_1,N_2$ independently under the common tilted law, and put $a=c\lambda/k$. The pair contribution
$$
\tfrac12\mathbb E_{t,N}\left[(N_1-N_2)^2\mathbf1_{\min(N_1,N_2)\le a}\right]
\le \Pr_{t,N}(N\le a)\left(a^2+\mathbb E_{t,N}N^2\right)
$$
by the union bound, independence and nonnegativity. When $tm\le1$, (1) and the preceding second moment bound give $O(m^2\lambda^{-r}L^{o(1)})=o(m^2/\log M)$ since $r(C-\delta)>1$.

When $tm\ge1$, the second moment improves by tilting alone. For $s\ge1$ Jensen's lower bound on the normalizing denominator gives
$$
\Pr_{t,N}(N\ge sm)\le e^{-tm(s-1)}\le e^{1-s}.
$$
Integrating this tail yields $\mathbb E_{t,N}N^2\ll m^2$. Thus the pair contribution is $o(m^2/\log M)$ on the entire range
$$
0\le tm\le r\log\lambda-\log L-\omega_n
$$
of §1, by (1). In particular this controls the separated pairs with such a member. Pairs with both counts above the cutoff and a large difference remain uncontrolled. The estimate uses the cited two-point theorem for $N$ in addition to the score argument for the small tilts.

## 8. Adjacent low counts over a period

An alternative to controlling the whole variance is to compare consecutive cumulative counts. Set $W=\sum_{i=1}^H I_i$ and $\nu=H\beta\asymp\lambda$. Over a period, for **every** vector $v\in\{0,1\}^H$ of weight $j$,
$$
\Pr_*((I_i)=v)=(1+O(H^2/(z\beta^2)))\beta^j(1-\beta)^{H-j}.
$$
Indeed in §6 condition the independent model at each shift on $I_i=v_i$ instead of tilting. Each site's density is at most $1/\beta$ since $\beta<1/2$ eventually. Thus collision probability is $O(H^2/(z\beta^2))$ and the mean of $B_i-1$ is $O(H/(z\beta))$. The upper and lower likelihood estimates go through with those errors. They tend to zero uniformly even for specified rare vectors.

Consequently $W$ has relative error $o(1)$ against the binomial probabilities at every count. After any tilt $e^{-tW}$, $t\ge0$, the same uniform relative comparison holds with success parameter $\beta_t=\beta e^{-t}/(1-\beta+\beta e^{-t})$ by division by the normalizing sums. In particular its tilted variance is at most $(1+o(1))H\beta_t(1-\beta_t)$ by centering at $H\beta_t$. Conversely center the lower probability comparison at the actual tilted mean. The binomial second moment about that center is at least the binomial variance, giving the matching lower bound with relative error $o(1)$. With $A_*(j)=\Pr_*(W\le j)$, the binomial adjacent mass ratio gives
$$
A_*(j)\le \frac{4(j+1)}{\nu}A_*(j+1)\qquad (0\le j<H/2)
$$
for large $n$. Sum the mass comparison for orders $i$ and $i+1$ from $i=0$ to $j$, using $(i+1)(1-\beta)/((H-i)\beta)\le2(j+1)/\nu$.

This last inequality, with any fixed constant in place of four up to a sufficiently small fixed multiple of $\nu$, would suffice on the finite block. With constant four, iterate through $\lfloor\nu/8\rfloor$ steps to get at most $M 2^{-\lfloor\nu/8\rfloor}<1$ starts with $W=0$. The period estimate does not give this comparison on the block. Indeed pointwise relative agreement on **all vectors** cannot hold there. There are $2^H>M$ vectors, all with positive period probability. A useful finite comparison must use less information, such as the lower cumulative counts alone.
