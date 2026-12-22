# Choosing the step after sampling

David Rosa · 22 December 2026 · AI-assisted research with Codex

Use $F,H,r,X,M_d,A$ from [the interval moment proof](run-moments.md). Let $O(X)$ denote all available sites and put
$$
 \Phi(X)=\max_d M_d(X),\qquad M_D(X)=\sum_{d\in D} M_d(X)
$$
for a step set $D$. A run is a nonconstant $k$-term progression. Thus $M_D$ counts runs contained in $O(X)$ with step in $D$. Here $k\ge3$ is fixed. We prove two bounds.

1. For $n/m\ge(1+\eta)\ln n$ with fixed $\eta>0$ and $A=\lceil n/m\rceil H(m)-H$,
$$
 \|\Phi\|_2\le C_{k,\eta} A+\exp(C_k\sqrt{\ln n})+O_{k,\eta}(1).
 \tag{1}
$$
This takes the maximum inside the expectation. In particular $\|\Phi\|_2=o(H)$ off a set of logarithmic density zero.
2. If $H-r\ge\varepsilon H$ with fixed $\varepsilon>0$, then at every sufficiently large such length at least $cH$ runs are available except with probability at most $\exp(-c\ln^2 n)$. Furthermore, suppose along a sequence of these lengths some integer $m$ satisfies
$$
 Q=n/m,\qquad \liminf Q/\ln n\ge\beta,\qquad
 A=o(H),\qquad 0<\beta<1.
 \tag{2}
$$
Then the same conclusion holds counting only a deterministic set $D$ of at most $n^{1-\beta+o(1)}$ steps. In particular for every fixed $0<\delta<\beta$ and all sufficiently large lengths along the sequence,
$$
 \Pr(\Phi<n^{\beta-\delta})\le \exp(-c\ln^2 n).
 \tag{3}
$$
The all-step lower bound depends only on $k,\varepsilon$. Constants for the restricted steps may also depend on $\beta,\delta$. Thus to rule out such a plateau it suffices to find a polynomially small fraction of samples with small maximum. This criterion does not require an upper bound on the second moment or even the first moment. We have no proof of the required frequency at all lengths.

## 1. Changes under deletion

Write $D_0(a,Y)$ for the number of runs in $O(Y)$ through $a$ and $L(Y)=\max_a D_0(a,Y)$. The [available-degree estimate (3)](available-degrees.md) gives
$$
 \mathbb E L(X)^h\le n e^{C_k h^2}\quad(h=1,2,\ldots).
 \tag{4}
$$
If $Y=X\setminus\{f\}$ with $f\in X$, then $O(X)\subseteq O(Y)$. For any newly available site $a$ there was a progression in $X\cup\{a\}$ using $f$. All its sites are in $O(Y)$ since $X$ is free and contains $Y$. Thus at most $(k-1)L(Y)$ sites become available. Each lies on at most $k$ runs of a specified step, and at most $L(Y)$ available runs altogether. It follows that
$$
 0\le M_d(Y)-M_d(X)\le k(k-1)L(Y),\qquad
 0\le M_D(Y)-M_D(X)\le(k-1)L(Y)^2.
 \tag{5}
$$
These are deterministic.

## 2. A weighted choice of step

Use the single-run edit from Sections 3–4 of [the interval moment proof](run-moments.md). Given $X$ and an available run of step $d$, clear the outside candidates, fill the run and apply the ordered repair to its unique progression. The free output $Y$ has the first site $i$ flagged, using the same flag rule at every step. For fixed $Y,d,i$, at most $C_k$ inputs are possible since these data identify the run and all candidate sites. The input and output differ on at most a constant $b=b(k)$ sites.

Take $t=\exp(C'_k\sqrt{\ln n})$ large enough that with probability at least $1-n^{-6}$ **all** free sets $Y'$ differing from $X$ in at most $b$ sites have $L(Y')\le t$. Indeed (4) with $h=\lceil\sqrt{\ln n}\rceil$ and Markov's inequality give any fixed polynomial saving by increasing $C'_k$. Counting all possible changes multiplies the number of exceptional inputs by at most $(n+1)^b$. On this good event, pass from $X$ to $X\cap Y$ and then to $Y$ by single edits, all free. By (5) all $M_d$ change by at most $u=bk(k-1)t$.

Use weights
$$
 p_d(X)=\frac{\exp(M_d(X)/u)}{\sum_e\exp(M_e(X)/u)}
$$
over feasible steps, for $n\ge k$. Then
$$
 \Phi(X)\le \sum_d p_d(X) M_d(X)+u\ln n.
$$
This follows by writing $u$ times the log of the denominator as the weighted mean plus $u$ times the entropy in nats. On any good input the edit gives $p_d(X)\le e^2p_d(Y)$, even when the maximizing step changes.

Let $Z(Y)$ be the total number of flags in [Section 2 of the interval moment proof](run-moments.md). Counting edits weighted by $p_d(X)M_d(X)$ for each available run of step $d$ gives
$$
 \mathbb E\left[\mathbf1_{\rm good}\sum_d p_d(X) M_d(X)^2\right]
 \le C_k\mathbb E[(\Phi(Y)+u)Z(Y)]
$$
where the right expectation is over a uniform free $Y$. Indeed for each flag the inverse multiplicity for fixed $d$ is bounded, and the output weights sum to one over $d$. This is a counting bound, with no stationarity assumption on the edit. On the bad event the mean contribution is at most $n^{-4}$ since each $M_d\le n$. By Jensen and Cauchy–Schwarz,
$$
 \|\Phi\|_2^2\le 2u^2\ln^2 n+2n^{-4}+C_k(\|\Phi\|_2+u)\|Z\|_2.
$$
Absorb the linear term using $2xy\le x^2+y^2$ with rescaling. By [the flag bound (5) in the interval moment proof](run-moments.md) $\|Z\|_2\ll_{k,\eta}\sqrt{A(1+A)}$, proving (1). The density assertion follows from the dyadic comparison there, since $H\ge r=n^{1-o(1)}$.

## 3. From missing sites to available runs

For any deterministic $D$, let $S_D(X)$ be the maximum size of a collection of pairwise disjoint runs of steps in $D$, each with exactly one missing site $v$ and a point $f$ of the run in $X$ belonging to **every** progression in $X\cup\{v\}$. Other progressions made by inserting $v$ need not have step in $D$. There is no simultaneous insertion requirement in this definition.

For any fixed $0<\gamma<1$ and integer $n^\gamma\le s\le n$, we have
$$
 \Pr\{S_D\ge s,\ M_D\le s/(16k)\}\le\exp(-c_{k,\gamma}\ln^2 n)
 \tag{6}
$$
for large $n$, uniformly in the choice of $D$. To see this, set $J=n^{\gamma/2}$ and call a free set $Y$ bad if $(k-1)L(Y)^2>J$. By (4) with $h=\lfloor c'\ln n\rfloor$ for sufficiently small $c'=c'(k,\gamma)>0$ the bad fraction is at most $\exp(-c''\ln^2 n)$.

For $0\le i\le l=\lfloor s/(16kJ)\rfloor$ let $P_i$ be the probability that
$$
 S_D\ge s-i,\qquad M_D\le s/(16k)+iJ.
$$
For each input at stage $i<l$ take a deterministic maximum collection and one designated $f$ in each run. Each choice gives a distinct free output $Y=X\setminus\{f\}$. All other runs of the collection retain their missing sites and their required common points, since they are disjoint and deletion cannot create a new progression. The edited run becomes fully available: $v$ can now be inserted, and the original sites of $X$ are all available. If $Y$ is good then (5) puts it at stage $i+1$. There are at most $kM_D(Y)$ preimages with their choices, by specifying the edited run and $f$ in it. For bad outputs there are at most $n$ since $f$ recovers $X$ and identifies the choice in its deterministic collection. Thus
$$
 (s-i)P_i\le k\big(s/(16k)+(i+1)J\big)P_{i+1}+n\Pr(\text{bad}).
$$
The coefficient of $P_{i+1}$ after division is at most $1/4$. Iterating proves (6) because $l\gg_k n^{\gamma/2}$.

## 4. Applying the deficit hypothesis

The lists of [the disjoint-step theorem](disjoint-steps.md) are subcollections allowed in $S_D$. Indeed the original family there is admissible, so each missing site has a common point of all witnesses and this point belongs to its retained run. The retained runs are disjoint. With all steps, $S_D\ge c_0H$ except with probability at most $2^{-c_0 H}$ when $H-r\ge\varepsilon H$. Under (2) we can take just the step set from that theorem, obtaining the same lower bound up to constants except with probability at most $2^{-c_0 H/\sqrt{\ln n}}$. These steps are below $m$ and the log weight of primes through $\min(Q,\beta\ln n)$ not dividing them is $o(\ln n)$.

Apply (6) with $s=\lfloor c_0H\rfloor$ and $\gamma=1/2$. This gives the two lower bounds for $M_D$ because $H=n^{1-o(1)}$. Under (2), $\Phi\ge M_D/|D|\ge n^{\beta-o(1)}$ on the resulting event, proving (3).

**Remaining obstruction.** The step maximizing the available count may depend on $X$. To exclude a plateau of parameter $\beta$, even $\Pr(\Phi<n^{\beta/2})\ge n^{-100}$ would suffice along it. Neither this fraction nor an argument ruling out both entropy drops without such a plateau is proved here.
