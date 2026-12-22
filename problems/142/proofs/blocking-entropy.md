# Charging a blocked site to a cut in entropy

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. A free set contains no nonconstant arithmetic progression of length $k$. Let $X$ be a uniform free subset of $[n]$, $F(n)$ the number of choices, $H=H(n)=\log_2 F(n)$ and $r=r_k(n)$ the maximum free size. Set $\Delta=H-r$. Write $\mathcal H$ for Shannon entropy in bits, $h$ for binary entropy and $I$ for mutual information. All logs except $\ln$ are binary.

The aim is to detect exceptional lengths for the counting problem associated with Erdős #142. We give a quantitative test at the endpoint $n/\ln n$ of the [earlier comparison](grid-threshold.md). A related test describes where the obstruction must occur in a random free set. We have no proof excluding every exception and no explicit asymptotic for $r$.

## 1. A weight on insertion failures

Choose **any** fixed order of the sites. For site $i$ let $P_i$ be the bits of $X$ strictly before it in this order, and $p_i=\Pr(i\in X\mid P_i)$. A site is blocked if the other sites of $X$ complete a progression with it. For each blocked site choose any witnessing progression, of step $d_i$. The choice may depend on the entire sample. Put
$$
 w_i=\mathbf1_{i\text{ blocked}}\log\frac1{1-p_i},
 \qquad W=\mathbb E\sum_i w_i,
 \qquad B=H-2\mathbb E|X|.
$$
Then, uniformly in the order,
$$
 c_k\Delta\le B,\qquad
 W\le B\le C_k W\log(2H/W).
 \tag{1}
$$
Use the continuous convention at zero. Throughout, $c_k,C_k$ denote positive constants depending only on $k$, which may vary.

For the first inequality we spell out the tangent argument from [the overlap note](overlap.md). Put $Z(t)=\sum_{A\text{ free}}t^{|A|}$, $x=\ln(1+t)$ and $f(x)=x+\ln(1-(1-e^{-x})^k)$. The [bounded-rank interpolation theorem](union.md) gives
$$
 \ln Z(t)\le rx+\Delta\ln 2\,f(x)/f(\ln 2)
 \qquad(t\ge1).
$$
There is equality at 1. Differentiating from the right in $x$ gives $2\mathbb E|X|\le r+\Delta\ln 2\,f'(\ln 2)/f(\ln 2)$. The coefficient of $\Delta$ is strictly less than one since $f(0)=0$ and $f$ is strictly concave. Indeed $f'(x)=1-kz^{k-1}/(1+z+\cdots+z^{k-1})$ for $z=1-e^{-x}$.

Given all the other bits, bit $i$ is either forced absent or fair. Thus $p_i\le1/2$ and $\Pr(i\text{ blocked}\mid P_i)=1-2p_i$. By the entropy chain rule,
$$
 B=\sum_i\mathbb E[h(p_i)-2p_i],\qquad
 W=\sum_i\mathbb E[(1-2p_i)\log(1/(1-p_i))].
 \tag{2}
$$
The difference of the two summands is $p_i\log(1/(4p_i(1-p_i)))\ge0$.

For the upper bound on $B$, the ratio of the first integrand to the second in (2) is bounded on $[1/4,1/2)$, with finite limit at $1/2$. Record the subset $Y$ of occupied sites with $p_i<1/4$. Since the earlier bits of $Y$ are determined by $P_i$, the chain rule gives
$$
 \sum_i\mathbb E[\mathbf1_{p_i<1/4}h(p_i)]\le\mathcal H(Y),
 \qquad \mathbb E|Y|\le 2W.
$$
The latter follows from $\log(1/(1-p))\ge p$. The fact that $Y$ is itself free removes the ambient length from the entropy bound.

Indeed, for $0<W\le H$ use the [decision tree, Sections 1–2](one-progression.md) on $Y$ with $L=(2H/W)^2$. Its leaf index costs $O_k(r\log(2L)/\sqrt L)$ bits and each leaf has at most $s=\lceil C_k H\sqrt L\rceil$ unqueried coordinates. Pad the unqueried string with zeros to length $s$, choosing $C_k$ so $s\ge4W$. Its entropy is at most $s h(2W/s)$ by subadditivity, concavity and the expected number of ones. The index and string determine $Y$, giving $\mathcal H(Y)=O_k(W\log(2H/W))$. If $W=0$, (2) forces every $p_i$ to be zero or $1/2$ almost surely. This proves (1).

## 2. A cut with no degree factor

Partition the sites into parts $G$ which are arithmetic progressions, allowing singletons. Write $X_G$ for their bit vectors. Call a chosen witness separated at $i$ if all its other sites lie outside the part containing $i$. Then
$$
 2^{1-k}\mathbb E\sum_{i\,\text{blocked}} w_i\mathbf1_{\text{separated at }i}
 \le \sum_G\mathcal H(X_G)-H
 \le \sum_G H(|G|)-H .
 \tag{3}
$$
The left inequality holds for arbitrary partitions.

To see this, independently color the parts with fair bits, forming two sides $U,V$. For fixed colors, the middle expression dominates $I(X_U;X_V)$ by subadditivity. The chain rule in the original site order gives
$$
 I(X_U;X_V)=\sum_i I(X_i;X_{O_i}\mid P_i),
$$
where $X_i$ denotes the membership bit and $O_i$ consists of **later** sites on the opposite side. Indeed each summand is the entropy of the opposite future given the past minus its entropy after revealing $X_i$. Equivalently, telescope the mutual information between the two remaining sides conditional on all bits revealed so far.

The summand is the expected binary relative entropy of the conditional law given $P_i,X_{O_i}$ with respect to the law given just $P_i$. If all the other sites of a witness lie on the opposite side, the former law forces absence, so the relative entropy is $\log(1/(1-p_i))$. All other contributions are nonnegative. Given the sample, a separated witness has this color pattern with probability at least $2^{1-k}$. Averaging proves (3). Neither the colors nor the partition are used to choose the site order.

## 3. Testing the exact logarithmic endpoint

Write $Q=n/m$ for an integer test length $1\le m\le n$, and set
$$
 A=\lceil Q\rceil H(m)-H\ge0,\qquad
 \vartheta_k(T)=\sum_{k<q\le T,\ q\ \mathrm{prime}}\ln q.
$$
Here $Q$ itself may be real. For every $k<T\le n$,
$$
 [\vartheta_k(T)-\ln n] W
 \le 2^{k-1}\left[
 2A\vartheta_k(T)+H(m)\sum_{k<q\le T,\ q\ \mathrm{prime}}(q-Q)_+\ln q
 \right].
 \tag{4}
$$
In fact replace the left side by the stronger quantity
$$
 \mathbb E\sum_{i\,\text{blocked}}w_i
 \left(\vartheta_k(T)-\sum_{k<q\le T,\ q\ \mathrm{prime},\ q\mid d_i}\ln q\right).
 \tag{5}
$$
The sum subtracted is at most $\ln d_i\le\ln n$.

For $q\le Q$, apply the [two orientations of the grid partition](grid-threshold.md). From each end in turn, split $\lfloor n/(qm)\rfloor$ strips of length $qm$ into residue classes of length $m$, and the leftover interval into consecutive pieces of length at most $m$, all but possibly one of length $m$. Each partition costs at most $A$ in (3). Each site belongs to a length-$m$ residue grid in at least one orientation, since the strips cover at least half the interval. If $q\nmid d_i$, the other sites of the witness have different residues from $i$ because $q>k$. Thus at least one orientation separates it.

For $q>Q$, take the full residue classes modulo $q$. Each has length at most $m$, and the cost is at most $qH(m)-H\le A+(q-Q)H(m)$. The same separation holds. Summing with weights $\ln q$ proves (4) and (5).

**Endpoint theorem.** Along any sequence $n\to\infty$, suppose some $m=m(n)$ satisfies
$$
 \liminf\frac{n}{m\ln n}\ge1,\qquad
 H(m)/m\le(1+o(1))H/n.
 \tag{6}
$$
Then $B=o(H)$, $H\sim r$, and two independent uniform free sets have at least $H/4$ common sites with probability $2^{-o(H)}$.

Indeed $A=o(H)$ since $Q\to\infty$. Take $T=(1+u)\ln n$ with $0<u<1$ fixed. The prime number theorem gives $\vartheta_k(T)-\ln n=(u+o(1))\ln n$. The primes above $Q$ in the sum have total log weight at most $(u+o(1))\ln n$ and $(q-Q)_+\le (u+o(1))\ln n$. Since $H(m)\le (H+A)/Q$, (4) gives $\limsup W/H\le 2^{k-1}u$. Let $u\downarrow0$ and apply (1). For the overlap conclusion both samples lie in a fixed maximum set at cost $2\Delta$ bits. On this event their overlap is binomial on $r$ trials with probability $1/4$, so its mass at $\lceil H/4\rceil$ costs $o(H)$ bits by Stirling's formula.

For a fixed margin $Q\ge(1+\eta)\ln n$ with $\eta>0$, take $T=(1+\eta)\ln n$ instead. For $0<A\le H$ this gives
$$
 \Delta\ll_k B\ll_{k,\eta} A\log(2H/A).
 \tag{7}
$$
For $A=0$ both vanish for sufficiently large $n$. The comparison uses (1) and $W\le\min(H,O_{k,\eta}(A))$. For $W<A$ use boundedness of $t\log(1/t)$ with $t=W/A$, and for $W\ge A$ simply bound $\log(2H/W)$ by $\log(2H/A)$.

The alternative forward test requires just $\liminf N/(n\ln N)\ge1$ and $H(N)/N\ge(1-o(1))H/n$ for some $N\ge n$ tending to infinity. Apply (6) at $N$ with test length $n$, then use $r(N)\le\lceil N/n\rceil r(n)$ to obtain $H(n)\sim r(n)$ and the same overlap conclusion at $n$. This argument for the forward test does not assert $B(n)=o(H(n))$.

## 4. Where a surviving exception has to concentrate

Here the weight is on the full uniform law, with no passage to a favorable induced subset. Fix $0<\beta<1$. Suppose
$$
 \liminf Q/\ln n\ge\beta,\qquad A=o(H).
$$
If $\Delta\ge\varepsilon H$ for a fixed $\varepsilon>0$, then for **every** reveal order there is weight at least $c_{k,\varepsilon}H$ on blocked sites where **every** insertion witness has step in the same deterministic set of at most $n^{1-\beta+o(1)}$ integers. The set may be chosen independently of the order and sample.

To prove this, take $T=\min(Q,\beta\ln n)$ and $a=\sqrt{A/H}+1/\sqrt{\ln n}$. Retain steps $1\le d<m$ satisfying
$$
 \sum_{k<q\le T,\ q\ \mathrm{prime},\ q\nmid d}\ln q\le a\ln n.
 \tag{8}
$$
In (5) choose at each blocked site a witness maximizing the left side of (8). Since $T\le Q$, the weight of sites with even one witness violating (8) is at most $2^k A\vartheta_k(T)/(a\ln n)=o(H)$. For the size cutoff choose instead a witness with largest step. The consecutive partition into pieces of length $m$ and a possible remainder separates every witness with step at least $m$. Thus (3) bounds the weight of this second exceptional event by $2^{k-1}A$. The claim about weight follows from (1), which implies $W\gg_{k,\varepsilon} H$.

Each retained step is divisible by a product of distinct primes at most $T$ of size at least $\exp(\vartheta_k(T)-a\ln n)=n^{\beta-o(1)}$. There are at most $2^{\pi(T)}=n^{o(1)}$ candidate products by the prime number theorem. Counting multiples up to $n$ proves the assertion. For example, if in one order one can select witnesses whose normalized step distribution (mass $\mathbb E\sum_i w_i\mathbf1_{d_i=d}/W$ on step $d$, summing over blocked sites) has entropy $(1-o(1))\log n$, these hypotheses force $\Delta=o(H)$. Otherwise almost all its mass would lie on the displayed set along an exceptional subsequence. Conditioning on membership in that set bounds the entropy there by $(1-\beta+o(1))\log n$.

The prescribed-step matching in [the earlier example, Section 7](lower-overlap.md) explains why one cannot assume such dispersion from the degree of an induced system. The unresolved issue is the weight of these concentrated configurations in the full interval.

## 5. A quantitative restriction on simultaneous drops

For $0<\varepsilon\le1$ put $v=\varepsilon/\log(2/\varepsilon)$. There are constants $b_k,d_k>0$ such that if $\Delta\ge\varepsilon H$, then at sufficiently large $n$ depending on $k,\varepsilon$,
$$
 \frac{H(m)/m}{H/n}\ge1+d_k v^2
 \quad\text{for all }\quad
 1\le m\le\frac{n}{(1-b_k v)\ln n}.
 \tag{9}
$$
In particular the required shorter-side drop extends a fixed distance **past** the earlier cutoff for a fixed deficit.

Indeed (1) gives $W/H\ge c_k v$ with $c_k$ independent of $\varepsilon$. To see this, for $0<t\le1$ use $\log(2/t)\ll t^{-1/2}$ first to get $W/H\gg_k\varepsilon^2$, then substitute back. Set $u=b_k v\le1/4$. For $Q\ge(1-u)\ln n$ take $T=(1+u)\ln n$ in (4). For large $n$, $\vartheta_k(T)-\ln n\ge u\ln n/2$, and the primes above $Q$ through $T$ have total log weight at most $3u\ln n$ and excess at most $2u\ln n$. If $A\le H$, then $H(m)\le 3H/\ln n$. Thus
$$
 c_k v u\le C_k(A/H+u^2).
$$
Choose $b_k$ small enough to absorb the quadratic term. Hence $A/H\gg_k v^2$, also true if $A>H$. Replacing $\lceil Q\rceil$ by $Q$ costs a relative factor $1+O(1/\ln n)$, proving (9).

In the other direction, after decreasing $b_k,d_k$ if needed, the same exceptional $n$ must satisfy
$$
 \frac{H(N)/N}{H/n}\le1-d_k v^2
 \quad\text{whenever}\quad N\ge n,\quad N/n\ge(1-b_k v)\ln N.
 \tag{10}
$$
Indeed $r(N)/N\le(1+n/N)(1-\varepsilon)H/n$. If $H(N)/N\le (1-\varepsilon/4)H/n$ there is nothing to show. Otherwise $H(N)-r(N)\ge (\varepsilon/2)H(N)$ for large $n$. Apply (9) at $N$ with test length $n$ and deficit $\varepsilon/2$, noting that $(\varepsilon/2)/\log(4/\varepsilon)\ge v/4$. Inverting the density ratio only changes the constant.

These inequalities exclude simultaneous drops that are too small or too far from the candidate length. They leave possible a sufficiently large pair of nearby drops. The scalar example in [the earlier note](grid-threshold.md) still allows this behavior.

## 6. Excluding the localized matching from the full law

There is a separate restriction on the geometry of a candidate explanation. For $f=H$ or $f=r_k$,
$$
 f(2n)\ge (10/9) f(n)-O(1).
 \tag{11}
$$
In particular the uniform law on the whole interval gives exponentially small probability to support in **any** interval of length $n/2+o(n)$, even allowing $o(H)$ points outside it.

To prove (11), take $n=3l$ first. Combining two intervals of length $2l$ at opposite ends of $[6l]$ gives $f(6l)\ge2f(2l)$. There is no crossing triple, since the gap between the intervals exceeds the span of either. A second packing uses
$$
 [1,l],\quad [2l+1,2l+\lfloor l/2\rfloor],\quad [5l+1,6l].
$$
Again no triple can use two points of one interval and one of another. A triple using all three would have twice its middle at most $5l$ and the sum of its extremes at least $5l+2$. A crossing $k$-term progression would have a crossing consecutive triple. Thus the choices in these intervals are independent and
$$
 f(6l)\ge 2f(l)+f(\lfloor l/2\rfloor)\ge(5/2)f(l)-1/2
$$
by subadditivity, with $f(0)=0$. Now $f(3l)\le f(2l)+f(l)\le (9/10)f(6l)+1/5$. Rounding down to a multiple of three costs at most two units by interval restriction.

For any $s=o(n)$, $H(s)=o(H(n))$. For example, iterate (11) a fixed number of times, use monotonicity and $H(n)\to\infty$, then let the number of iterations grow. Hence any interval of length $n/2+o(n)$ contributes at most $(9/10+o(1))H$ bits. The free sets of size at most $t=o(H)$ have log count $o(H)$ by the sparse coding argument of Section 1 applied to their uniform law with $L=(2H/\max(1,t))^2$. Multiplying the counts and allowing at most $n^2$ choices of interval gives probability at most $2^{-(1/10-o(1))H}$, since $H\gg\log^2 n$ by the [digit bound](counting-addendum.md).

In particular the [prescribed-step construction](lower-overlap.md) in Section 7 there, with $d=o(n)$ and bases in $[\lceil n/2\rceil]$, is contained in just such an interval. Within that matching of $M$ blocks the first revealed site of each block contributes expected weight $\log(2(1-2^{-k}))/(2^k-1)$ under the induced uniform law. Indeed the inclusion probability is $(2^{k-1}-1)/(2^k-1)$ and the other sites must all be present for blocking. So the weight there really is linear and concentrated on one step, yet even allowing sparse additions to these supports has exponentially small probability under the full law. This does not exclude matching configurations spread throughout $[n]$, or samples with additional points of linear total size elsewhere.

**Remaining limitation.** Inequality (11) rules out the flat segment of the earlier scalar $R$ profile across a doubling. It still cannot remove all exceptions. For instance replace both earlier profiles $f(t)=R(t),J(t)$ by $\sqrt{t f(t)}$. Their densities remain nonincreasing, their growth across a doubling is at least $\sqrt2$, and the ratio at $2N$ is $\sqrt{3/2}$. The density of the modified $J$ at $2N$ is $\sqrt{3d/4}$, flanked by $\sqrt d$ and $\sqrt{d/2}$. Even the earlier scalar comparison for $1\le m\le t/3$ persists. During a change put $x=R(t)/(dt)\in[1/2,1]$. Then $J(t)/(dt)\le(1+x)/2$ and
$$
 \sqrt{(1+x)/2}\le (1-b)\sqrt x+b,\qquad b=\log_2(2(1-2^{-k})).
$$
For $x<1$ the required coefficient is $(1+\sqrt x)/(2(\sqrt{(1+x)/2}+\sqrt x))\le 1/\sqrt2<b$. The shorter modified extremal density is at least $\sqrt d$. Outside a change the profiles agree. This tests only the scalar comparisons, with no claim that these profiles come from free sets.
