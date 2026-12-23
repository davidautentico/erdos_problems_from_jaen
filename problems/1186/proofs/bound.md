# A superexponential upper bound for interval progression multiplicity

David Rosa · Erdős problem 1186 · 22 December 2026

## Statement and provenance

For fixed $k\ge3$, let $A(n;k)$ be the minimum number of monochromatic
progressions $(a+jd)_{0\le j<k}$ in a two-coloring of $[n]$, counting
each $d>0$ once per start. Write $\delta_k=\liminf_{n\to\infty} A(n;k)/n^2$.

**Theorem.** As $k\to\infty$,

$$
2(k-1)\limsup_{n\to\infty} A(n;k)/n^2
\le k^{-(1/4-o(1))k}.
$$

In fact for each sufficiently large $k$ a single periodic coloring achieves
this bound. The order of $\delta_k$ remains open.

The starting point is OpenAI, [Quantitative Superexponential Bounds for van der Waerden Numbers](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf),
especially §§2–6. Its Theorem 6.3 already implies the displayed type of
bound with $10^{-5}$ in place of $1/4-o(1)$ by periodic repetition.
We retain the two systems of circle coordinates, adaptive cuts, local
lemma and sparse perturbation by squared norm bands. We give the argument
in full. Key changes are to count whole words through a repeated label,
localize the perturbation events as well, and randomize the center of the
norm separately in each coarse box. We control the *fraction* of surviving
progressions instead of requiring zero survivors at nonzero steps.

## 1. Coordinates and labels

In the rest of the proof $k$ is sufficiently large, $L=\log k$ and

$$
D=\lfloor\sqrt k/L^3\rfloor,\quad H=\lceil DL^2\rceil,\quad
\lambda=\prod_{\ell\le H\text{ prime}}\ell^{\lfloor L/\log\ell\rfloor},\quad \epsilon=L^{-1/4},\quad p=L^6/\sqrt k.
$$

Choose a prime $q$ between $k^{k/D}$ and $2k^{k/D}$ by Bertrand's
postulate. Put $N=q^D$, $G=\mathbb Z/N\mathbb Z$. Thus $\log N\sim kL$,
$\log q\sim\sqrt k L^4$ and $q>k>H$. Every progression in $G$ of
nonzero step has $k$ distinct terms, since the order of its step is at
least $q$. All progression statements below concern nonzero steps unless
specified otherwise.

Use representatives in $[0,1)$ for the circle coordinates

$$
x_i(n)=n/q^i\pmod1,\qquad y_i(n)=\lambda x_i(n)\pmod1,
\qquad 1\le i\le D.
$$

For distinct $n,m$ the vectors $q y(n)$ and $q y(m)$ differ by at least
one in some coordinate. Indeed, if $q^a$ exactly divides $\lambda(n-m)$
using integer lifts, then $a<D$ and coordinate $a+1$ has circle distance
at least $1/q$ before scaling.

Partition each $x$ circle into equal intervals of width $w=k^{-5}/\lambda$.
Partition each $y$ circle into $k^3$ equal coarse intervals. Refine them
so the fine interval containing $z$ has width at most

$$
k^{-4}(\rho(z)+N^{-1}),
$$

where $\rho$ is distance to the nearest coarse endpoint. This takes only
$k^{O(1)}$ fine intervals. On each half of a coarse interval use distances
from its outer endpoint of the form $N^{-1}((1+k^{-4})^b-1)$ for integers
$b\ge0$, stopping at the midpoint and truncating there. The bound holds
even on closures and there are $O(k^4\log N)$ cuts per half. Use left-closed,
right-open intervals throughout, in increasing coordinate order.
The label $B(n)$ lists the $D$ intervals for $x$ and $D$ fine intervals for
$y$. It determines the coarse product box $C(n)$ of $y$.

## 2. Words and returns

Write $n_j=a+jd$ for $0\le j<k$. The word is $(B(n_j))_j$.
We use two counts.

* The logarithm of the number of words is $O(D(\log\lambda+L))=o(\epsilon^2 k)$.
* Among words with a repeated label, the number containing any specified
  label is at most $\exp(O(DL))$.

For the first count, for a scalar partition with $F$ endpoints the word
from $u+jv\pmod1$, $u,v\in[0,1)$, is determined by comparisons with
integer translates of the endpoints, using $O(k^2 F)$ lines in $(u,v)$.
An arrangement of $s$ lines has $O((s+1)^2)$ faces of all dimensions,
so this handles equality too. Multiply the counts for all coordinates
independently and use $\log\lambda\le HL$.

For the second count let $h$ be the smallest gap between equal labels.
There is an integer vector $t$ modulo $h$ and a real vector $u$ with
$\|u\|_\infty\le w$ such that

$$
x(d)=(t+u)/h\pmod1.
$$

Indeed $u$ is the representative difference at a witnessing pair.
Fix $h,t$ and the index $r$ of the specified label. At position $j$ the
unreduced coordinate is
$x_i(n_r)+(j-r)(t_i+u_i)/h$. Its range has width at most $(2k+1)w$,
meeting only $O(k)$ grid endpoints, including their translates. Thus
$O(k^2)$ lines in the two scalar parameters suffice per coordinate.
Count the $y$ words freely as before, and multiply by at most $k^{D+2}$
choices of discrete data. This proves the second count.

The vector $t/h$ has order $h$ on the torus. Otherwise a common divisor
$e>1$ of $h$ and all $t_i$ gives displacements $u/e,\lambda u/e$ modulo
one at gap $h/e$. The actual representative difference in $y$ at the
witnessing pair is $\lambda u$, since both it and $\lambda u$ have
absolute coordinates less than $1/3$ and agree modulo one. Convexity of
the label box now gives an intervening visit at gap $h/e$, impossible.

Write $s$ for the order of $\lambda t/h$. It divides $h$, and is either
one or greater than $H$, since $h<k$ and $\lambda$ contains the full
prime powers in $h$ for
primes up to $H$.

Call a progression **confined** if all its $y$ points are in one coarse
box. Then its $y$ representatives are affine in $j$, because all successive
differences are congruent and have absolute coordinates below $1/3$.
For a repeated label we have the following alternatives.

* If $s=1$, the progression is confined. In coordinate $i$ the step has
  real lift $b=\lambda u_i/h$. If the real path from $y_i(n_0)$ to
  $y_i(n_0)+(k-1)b$ meets a translated coarse endpoint with $b\ne0$,
  every sample has $\rho\le k|b|$. Also $|b|\ge1/N$ by the coordinate
  lattice. Every visited fine interval then has width at most
  $k^{-4}(k+1)|b|<|b|$. Distinct indices have circle distance at least
  $|b|$ since $k|b|<1/2$. This contradicts the repeat. A zero step
  stays in its assigned interval.
* If $s>H$, indices incongruent modulo $s$ belong to different coarse
  boxes. In some coordinate their rational displacement has circle
  distance at least $1/h$ and the drift is at most $k\lambda w=k^{-4}$.
  Hence each coarse box occurs at most $\lceil k/s\rceil\le 2k/H$ times.

## 3. Outer colors

Call a progression **exceptional** if it is confined and has a repeated
label. All other progressions are **ordinary**.

There is a bit $c(B)$ for each label such that on every ordinary
progression each bit occurs at least $(1/2-\epsilon)k$ times.

To see this, assign independent fair bits and test each distinct
ordinary word once. For label multiplicities $m_i$ the probability
of failure is at most $2\exp(-2\epsilon^2 k^2/\sum_i m_i^2)$ by the
weighted Hoeffding inequality. This is at most $2e^{-2\epsilon^2 k}$ for
words without repeats and $2e^{-\epsilon^2 H}$ otherwise, by Section 2.

Here and below we use the following direct form of the asymmetric
Lovász local lemma. For events on independent variables, let $b_E$ bound
the probability of event $E$. If $2b_E<1$ and the sum of $2b_F$ over
other events sharing a variable with $E$ is at most $1/2$, avoidance has
positive probability. Indeed the product of $1-2b_F$ is at least $1/2$,
so the usual local lemma applies with weights $2b_E$.

For any event, sum over all words without repeats using the first count,
and over at most $k\exp(O(DL))$ neighbors with repeats using the second.
The sum tends to zero since $DL=o(\epsilon^2 H)$. Fix successful outer
colors.

## 4. Separating the perturbation variables

Independently for each coarse box $C$, choose a vector $Z_C$ uniformly
in $[0,q]^D$. Define the key

$$
K(n)=\left(B(n),\left\lfloor\|q y(n)-Z_{C(n)}\|_2^2\right\rfloor\right).
$$

On a confined progression any key occurs at most twice. The scaled
points are on a line and separated by at least one. With signed distance
$t$ along the line measured from the projection of the center, the squared
distance is a constant plus $t^2$. Two points on the same closed half-line
have squared distances differing by at least one.

We can fix centers so that on **every ordinary progression** at most
$\epsilon k$ positions belong to keys that occur more than once.
A word without repeats already works. Otherwise each box contains at most
$2k/H$ positions. For a given pair in one box, equality of bands requires
the difference of squared distances to have absolute value below one.
Conditioning on all but a coordinate of the center where the two scaled
points differ by at least one, this is a linear test of slope at least
two in absolute value. Its probability is at most $1/q$. A box thus
has a collision with probability at most $k^2/q$, independently across
visited boxes. A violation needs at least $\epsilon H/2$ colliding boxes.
Over all progressions the failure probability is at most

$$
N^2 2^k (k^2/q)^{\epsilon H/2}=o(1),
$$

since $\epsilon H/D\to\infty$ and $\log N=D\log q$. Fix such centers.

## 5. Flipping and counting survivors

Independently for each key choose a Bernoulli bit of mean $p$ and
add it modulo two to its outer color. We first exclude monochromatic
exceptional progressions. Test each distinct exceptional key word separately for each
of the two target bits.
Each event of matching a specified bit has probability at most $(1-p)^{k/2}\le e^{-pk/2}$,
since there are at least $k/2$ distinct keys.

For each label word realized by a confined progression there are at most
$\exp(O(\log q+L))$ associated confined key words. Indeed the common
center is fixed, so the squared distances are a quadratic polynomial in
$j$ taking values in $[0,Dq^2]$. Comparing with all integers in this range
at each position uses $O(k(Dq^2+1))$ planes in three coefficient variables.
The number of faces of all dimensions is cubic at most in the number of
planes (or use the arrangement bound in §3 of the cited paper).

For words with repeated labels the second count of Section 2 now bounds
the number of exceptional events through a specified key by
$\exp(O(DL+\log q))$.
Thus the sum of local lemma weights $2e^{-pk/2}$ even over all events
touching any prescribed list of at most $k$ keys is $o(1)$, since
$DL+\log q=o(pk)$. Condition on avoiding every exceptional event.

For clarity, under this conditioning any event $E$ determined by at most
$k$ keys has probability at most twice its unconditioned probability.
Indeed for each bad event $F$ the probability given avoidance of any
subset of the other bad events is at most its local lemma weight. To
prove this, induct on the subset size. Split the subset into nonneighbors
and neighbors of $F$. Conditioning on avoidance of the former leaves
$\Pr(F)$ unchanged. Dividing by the conditional probability of avoiding
the latter increases the bound by at most two, by the chain rule and the
inductive bounds (the empty subset starts the induction). The same
division for $E$ now proves the assertion, using the weight sum for its
list of keys.

On any ordinary progression each target bit requires flips on at least
$(1/2-2\epsilon)k$ distinct keys by Sections 3 and 4. Thus after
conditioning, the probability of monochromaticity is at most
$4p^{(1/2-2\epsilon)k}$. By averaging there is a coloring in which the
fraction of monochromatic pairs $(a,d)\in G^2$, now including zero steps,
is at most

$$
N^{-1}+4p^{(1/2-2\epsilon)k}=k^{-(1/4-o(1))k}.
$$

Repeat this coloring periodically. For fixed $k,N$ and each pair of
residues for start and positive step, the number of admissible pairs
in $[n]$ is $n^2/(2(k-1)N^2)+O_{k,N}(n)$, by summing
$(n-(k-1)d)/N+O(1)$ over the allowed steps in the residue class.
This proves the theorem.

**Corollary.** For every fixed $0<c<1/8$ and all sufficiently large $k$,
the two-color van der Waerden number exceeds $\lfloor k^{ck}\rfloor$.
In the same conditional distribution restrict to the first
$\lfloor k^{ck}\rfloor<N$ residues. Every interval progression has nonzero
step in $G$. Its probability of monochromaticity is either zero or at most
$4p^{(1/2-2\epsilon)k}$. Summing over at most $k^{2ck}$ pairs gives $o(1)$.

**Effective range.** With natural logarithms the ordinary contribution
before averaging is
$$
4p^{(1/2-2\epsilon)k}=4k^{-\gamma(L)k},\qquad
\gamma(L)=(1/2-2L^{-1/4})(1/2-6\log L/L).
$$
A positive lower bound on the number of required flips here needs
$L>256$, or $k>e^{256}$ (about $1.51\cdot10^{111}$). Even at
$L=4096$ the exponent $\gamma(L)$ is only about $0.122$.
The corollary uses $2c<\gamma(L)$ with a fixed positive margin for
large $L$. The threshold 256 is necessary for this argument to
give decay. It does not certify the earlier asymptotic estimates
or give a sufficient finite cutoff for the theorem.

## 6. The gap on the lower side

For comparison, a simple averaging bound uses only dilations free of
small prime factors. For any fixed $m\ge k$, put
$J=\lfloor(m-1)/(k-1)\rfloor$. Then

$$
\delta_k\ge \frac{A(m;k)}{2(m-1)(m-k+1)}
\prod_{\ell\le J\text{ prime}} (1-1/\ell).
$$

Indeed restrict to $m$-term progressions in $[n]$ whose positive step
has no prime divisor at most $J$. Their count is
$n^2/(2(m-1))$ times the displayed product, up to $O_m(n)$ by periodicity.
Each contains at least $A(m;k)$ monochromatic subprogressions. A counted
$k$-term progression of step $d$ determines its relative step $j\le J$
uniquely, since in $d=jt$ all prime factors at most $J$, with multiplicity,
come from $j$. Thus $t$ is fixed too. There are at most
$m-(k-1)j\le m-k+1$ possible start indices inside the host, each fixing
the host. Double counting proves the inequality.

Taking $m=W_2(k)$ gives a positive lower bound.
This method needs an upper bound on the forcing length to reach a
comparable scale. There is also a necessary condition independent of
the method. If $G=\mathbb Z/M\mathbb Z$ has a two-coloring avoiding
all nonzero-step monochromatic $k$-term progressions, periodic repetition
gives $2(k-1)\delta_k\le1/M$. Thus a lower bound
$2(k-1)\delta_k\ge k^{-Ck}$ would itself rule out every such coloring
with $M>k^{Ck}$. We have no such exclusion.
