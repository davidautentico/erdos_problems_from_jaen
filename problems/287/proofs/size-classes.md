# Even and odd representations in a prime row

David Rosa · Partial result for Erdős #287 · 23 December 2026

## 1. Questions and results

In a putative representation of one with distinct denominators
and maximum $M$, take a prime $\sqrt M<p\le M$. Multiply by
$p$ and reduce modulo $p$. The included multiples $jp$ must
have $\sum_j 1/j=0$ in $\mathbb F_p$. If consecutive denominators
differ by at most two, omitting a site can force a neighboring
one into its row. Hence the need to test joint inclusions.

Let $J$ be the row of available cofactors, $n=|J|$,
$w_j=1/j$ and $v(S)=\sum_{j\in S}w_j$. Delete a set $A$
of at most $d$ sites, leaving $R=J\setminus A$ and $m=|R|$.
Write $K_A(x,l)$ for the number of subsets of $R$ with sum
$x$ and cardinality $l\bmod q$. A proposed table $N$ uses
the following necessary conditions.

* The counts are nonnegative integers. We also study the
  relaxation to nonnegative rational counts.
* The sum over $x$ in class $l$ is
  $\sum_{0\le k\le m,\ k\equiv l\bmod q}\binom mk$.
  Complementation sends $(x,l)$ to $(v(R)-x,m-l)$ with equal count.
* Count as mandatory contributions all subsets of size at most
  $r$ or with complement of size at most $r$. Each contributes
  once to its actual entry. Write $L_A$ for this lower bound.
* At every edge within the depth, with $i\in R$, require
$$
 N_A(x,l)=N_{A+i}(x,l)+N_{A+i}(x-w_i,l-1). \tag{1}
$$

To include all sites of $A$ one needs a positive sum over $l$
at $(A,-v(A))$. These are local equations. They do not impose
the full representation of one.

The [size recovery theorem](counts.md#6-recording-subset-sizes)
determines every entry if $d\ge1$ and $q+2r+d\ge n$.
We test this boundary in three regimes.

* **At 331**, with $n=16$ and $d=r=3$, the least modulus
  forcing the right answer on the specified joint request over
  the rationals is seven. Both minimum-norm integer examples
  from the [count note](counts.md#3-integer-errors-in-both-directions)
  split into rational even and odd counts. Both admit full
  integer splits at $r=2$. At $r=3$ an integral split of
  either would need signed kernel norm greater than 13.
* **For every prime $p\ge331$**, on $J=[1,p-1]$ with
  $1\le d\le p/64$ and $r\ge1$, the recovery inequality is
  necessary as well as sufficient for uniqueness, even over
  the integers. Below it, the count at zero at the root can
  change. In these examples the support remains full.
* **Near the entropy scale**, conditioning on any central
  subset size gives asymptotically uniform residue counts
  outside a small exceptional set of primes. This also yields
  sharpness for integer table recovery in the range of §6.

## 2. A finite integer test for parity

Set $q=2$. Write $U_A=N_A(\cdot,0)+N_A(\cdot,1)$ and
$D_A=N_A(\cdot,0)-N_A(\cdot,1)$. Write $K_A^+,K_A^-$ and
$L_A^+,L_A^-$ for the corresponding sums and differences.
Throughout this section $p$ is odd and $1\le d<n$.
Suppose the ordinary table $U$ is fixed, satisfies the
ordinary test and is integral. With $\tau_h f(x)=f(x-h)$,
(1) gives
$$
 D_A=(1-\tau_{w_i})D_{A+i}. \tag{2}
$$
The signed tables must have total zero. The remaining entry
conditions at depth $d$ are exactly
$$
 D_A\equiv U_A\pmod2,\qquad
 |D_A-L_A^-|\le U_A-L_A^+. \tag{3}
$$
Indeed, the two class counts are $(U_A\pm D_A)/2$.
The lower bounds propagate upward since every mandatory
parent subset has a mandatory child preimage.

**Reduction to one vector.** Choose any set $B$ of size $d$.
There is an integral parity split if and only if one can choose
an integral vector $D_B$ of total zero with
$D_B(v(J\setminus B)-x)=(-1)^{n-d}D_B(x)$, such that (3)
holds at all depth-$d$ nodes after the following transport.
For a change from $A$ to $C=A-i+j$ let $1\le k<p$ satisfy
$kw_j=w_i$ in the field. Then
$$
 D_C=\sum_{t=0}^{k-1}\tau_{tw_j}D_A. \tag{4}
$$
Indeed at the common parent,
$(1-\tau_{w_i})D_A=(1-\tau_{w_j})D_C$.
Each difference operator is invertible on real vectors of
total zero, since its kernel on all vectors consists of constants.
Equation (4) is the geometric sum for that quotient. These
operators commute and the product along a path depends only
on the initial and final sets. Thus every path gives the same
integer vector. Upward application of (2) also gives the same
table in all orders. To see the reflection directly, write
$$
 D_A=K_A^-*h,\qquad
 K_A^-=\prod_{j\in J\setminus A}(1-\tau_{w_j})\delta_0. \tag{5}
$$
Choose $h$ by inversion at $B$ on the space of total zero,
where $*$ denotes cyclic convolution. Reflection of $D_B$
makes $h$ even by uniqueness. Formula (5) gives the required
reflections throughout. This proves both directions.
For a fixed $U$, parity in (3) need only be checked at $B$.
Modulo two, the ordinary recurrence uses the same difference
operators. They are injective on the zero-total subspace
over $\mathbb F_2$ because $p$ is odd. The ordinary totals
are even since all remaining rows are nonempty.

## 3. Two alternatives at 331

Take $p=331$, first denominator $2p$, maximum $17p+1$ and
$J=[2,17]$. Cofactor 2 is required by the endpoint. Request
9 and 14 as well, so $B=\{2,9,14\}$ and $-v(B)=241$.
The true count is 34. One witness adds $3,4,10,11$.
Take $d=r=3$ unless otherwise specified. The [earlier enumeration](../code/weight_bound.py)
gives the two ordinary tables
$$
 U_A=K_A^+*g,\qquad
 g=\delta_0+P_a+P_b-P_c-P_e,\qquad P_i=\delta_i+\delta_{-i},
$$
where $(a,b,c,e)$ is $(38,116,77,105)$ or $(38,144,77,104)$.
Both give zero at the target. Each has $\sum|g|=9$.

Define the norm of the signed part as $\min_c\sum_x|h(x)-c|$,
over real constants $c$ in (5). This removes the indeterminacy
of the signed kernel under addition of a constant.

**Necessary cost of integrality.** If either $U$ admits an
integer parity split, its signed norm is greater than 13.
There is no a priori integrality assumption on $h$.

To prove this, choose a minimizing representative $h$. By (3)
and $K_B^+\equiv K_B^-\bmod2$,
$$
 K_B^-*(h-g)=0\quad\text{in }(\mathbb R/2\mathbb Z)^p .
$$
For each remaining weight $w$ multiply its factor
$1-\tau_w$ by $\sum_{i=0}^{k-1}\tau_{iw}$ with $kw=1$.
Thus $f=h-g\bmod2$ satisfies $(1-\tau_1)^{13} f=0$.
Its forward difference $\Delta f(x)=f(x+1)-f(x)$ also
satisfies $\Delta^{13} f=0$. Expanding periodicity as
$((1+\Delta)^p-1)f=0$ gives $p\Delta f=0$.
Indeed after extracting $p\Delta$, the remaining operator
on the module generated by the differences of $f$ is
$I+\sum_{j=2}^{12}(\binom pj/p)\Delta^{j-1}$, invertible
by a finite geometric sum. Consequently
$$
 f(x)=c+\frac2p Q(x)\pmod2
$$
for a polynomial $Q$ over $\mathbb F_p$ of degree at most 12.
This follows by subtracting $f(0)$ and using the binomial
basis $\binom{x}{j}$ for the finite differences.

If $Q$ is nonconstant, consider the 322 positions outside the
support of $g$. Their real $h$ values belong to one translate
of $(2/p)\mathbb Z$ and each value occurs at most twelve
times. In the sorted list, each twelfth step therefore
increases by at least $2/p$. Split the list by index modulo
twelve into ten chains of length 27 and two of length 26.
A chain of length $s$ with spacing at least $2/p$ has sum
of absolute values at least $(2/p)\lfloor s^2/4\rfloor$
by pairing opposite ends. The norm is at least
$$
 (2/331)(10\cdot182+2\cdot169)=4316/331>13.
$$

Otherwise $h-g$ is constant modulo two. If the norm is at
most 13, all but at most 13 entries have absolute value
strictly below one. Outside the support of $g$, all these
small entries are equal. Their common value must be zero
because zero is a median of the minimizing representative.
Thus $h$ itself is integral and $h\equiv g\bmod2$.

Now there are just 10,528 symmetric integer candidates with
that parity and norm at most 13. Start with independent signs
at the four positive support indices and an odd central value
of magnitude 1, 3 or 5. Only when its magnitude is one can
we increase one noncentral magnitude by two, using the same
sign on an occupied index or either sign on an empty one.
This gives $16\cdot6+32(4+2\cdot161)$ possibilities.
The [checker](../code/size_classes.py) rejects every one by
the single node $B$ in (3) for each $g$. This proves the
norm bound. It leaves larger norms open.

**How far an integer split can extend.** Both ordinary examples
have integral splits on all nodes through depth two and every
triple meeting $B$. These are 274 of the 560 triples, including
$B$ itself. Thus even imposing all tests within two exchanges
of $B$ cannot decide the joint request. This statement concerns
a restricted set of nodes. The extension to the remaining 286
triples is forced by (4) once $D_B$ is chosen.

To verify, at $B$ the reflection parameter is 282 and the
reflection changes the sign since 13 sites remain. The
[first two vectors](../code/exchange.txt) list $D_B(x)$ at the 165
positions $x<(282-x)\bmod331$ in increasing order with
residues represented in $[0,330]$. Fill the reflected positions
by antisymmetry and the fixed position by zero. The
[exchange checker](../code/exchange.py) uses (4) and checks
(2) on every edge. For these particular vectors, exactly 63
and 70 triples disjoint from $B$ respectively violate (3). No earlier
node fails. I obtained the vectors by searching for small
values of the transported differences with the prescribed
parities, using a reduced lattice basis. The search is
heuristic. The displayed vectors are exact certificates.

**A complete integer split at order two.** For $q=2,d=3,r=2$,
both ordinary alternatives admit an integral split on the
entire deletion graph. Use lines three and four of the same
certificate in the same order and convention. They pass (3)
at every node with the order-two mandatory counts, so the
false answer survives. In fact their ordinary totals still
satisfy all order-three lower bounds. With the stronger
order-three bounds applied separately to each parity, these
particular assignments fail on ten and four triples respectively,
with 22 and eight deficient class entries. Each deficit is one.
These are different assignments from the two restricted
order-three examples.

At $B$ alone under the order-three bounds each reflected pair permits
$1+U_B(x)-L_B^+(x)$ choices by (3). The fixed position allows
only zero, valid in both cases. Multiplying gives numbers of
possible vectors with 216 and 211 decimal digits respectively.
This is before imposing the other triples and gives no lower
bound on the number of solutions of the full system.

**An extra test using moments.** For the true difference at
$B$ the following conditions hold, with $m=n-d$,
$$
 \sum_x x^k D_B(x)=0\pmod p\qquad(0\le k<m). \tag{M}
$$
In fact each of the $m$ factors of $K_B^-$ acts on test
polynomials by a difference and lowers their degree. At 331
the four certificates in file order have first moments
$11,228,284,63$ modulo 331. Thus even the first moment
detects each of these assignments. This test is additional
to the rules in §1.

More generally, given integer $D_B$ of total zero, (M) holds
if and only if (5) at $B$ has an **integer** kernel $h$.
Necessity follows by the same polynomial argument. To prove
sufficiency, invert one factor $1-\tau_w$ by cyclic partial
sums to give an integer vector $f$. This is possible since
$D_B$ sums to zero. Modulo $p$,
$$
 \sum_x x^k D_B(x)=\sum_x (x^k-(x+w)^k) f(x).
$$
For $1\le k<m$ the difference has leading coefficient
$-kw\ne0$ in degree $k-1$, since $m<p$. Thus all moments
of $f$ through degree $m-2$ vanish modulo $p$. If $m>1$
its total is a multiple of $p$ and a constant integer shift
makes the total exactly zero, preserving these moments because
$\sum_x x^j=0$ in the field for $0\le j<p-1$.
Iterate until the final factor has been inverted. When
reflection holds the kernel is even by uniqueness up to a
constant and evaluation at zero. If $D_B$ also has the parity
required by $U_B$, the integral $h$ can be shifted by a
constant to satisfy $h\equiv g\bmod2$, by injectivity of
each difference on the zero-total subspace modulo two.
This gives a direct criterion for imposing (M) without any
norm cutoff.

## 4. A sharp rational threshold for the joint request

For every $1\le q\le6$ there are rational tables satisfying
all the conditions of §1 with zero total at $(B,241)$.
For $q=1$ use either ordinary table. For $q=2$ both admit
such a split with the given ordinary table unchanged. For
$q=3,4,5,6$ the ordinary projections may differ. The
[certificate](../code/size_classes.txt) and
[checker](../code/size_classes.py) use the following convention.

Each line begins with $b=10^6$. Write $G_l(x)$ for a signed
initial array. Form $N_A$ by applying each remaining factor
$f(x,l)\mapsto f(x,l)+f(x-w_i,l-1)$ to $G$. Commutativity
gives (1) at every edge.

* The first two lines give $b h(1),\ldots,b h(165)$ in the
  order of the two kernels of §3. Extend evenly with $h(0)=0$.
  Use $G_0=(g+h)/2$ and $G_1=(g-h)/2$. The ordinary projection
  is automatically $U$.
* Lines three to six give $165q$ integers in blocks indexed
  by $0\le l<q$. Start with $G_0(0)=1$ and zeros elsewhere.
  For entry $t$ at index $1\le x\le165$ in block $l$, add
  $t/b$ to $(x,l)$ and $(-x,-l)$ and subtract $t/b$ at
  $(0,l)$ and $(0,-l)$, counting repetitions.

At each of the 560 deepest nodes the checker tests class
totals, reflection and every short lower bound, clearing
denominators $2b$ or $b$. These conditions propagate upwards
by (1). For $q\ge3$ the only holes after summing classes
at these nodes are 41 and 241 at $B$. Each of the six
tables has nonintegral entries. I found the coefficients
by projecting onto linear constraints, adding violated
inequalities and correcting rounded coefficients in the
target equalities. Only integer arithmetic enters verification.

For $q\ge7$ the size recovery theorem applies. Thus the
rational threshold is exact. A proof for smaller $q$ using
these conditions would have to use integrality or add
information.

## 5. Sharpness for integer table recovery

Take $p\ge331$ prime, $J=[1,p-1]$, $1\le d\le p/64$,
$r\ge1$ and $q\ge1$ integers. This is a genuine cofactor
interval, for instance with first denominator 2 and
$M=p^2-1$. We prove that the conditions of §1 determine the
whole integer table **if and only if**
$$
 q+2r+d\ge p-1.
$$
Sufficiency is the size recovery theorem. Suppose instead
$q+2r+d<p-1$. At every node put
$$
 N_A(x,l)=K_A(x-1,l)+K_A(x+1,l)-K_A(x,l). \tag{6}
$$
This preserves reflection, class totals, integrality and
all edge equations. We show that every entry actually
exceeds its mandatory lower bound.

Write $a=|A|$, $m=p-1-a\ge0.98p$. The available weights
are the nonzero field elements with $a$ further elements
removed. Let $F_k(x)$ be the true count of size exactly $k$
at this node. Use $Tf(x)=f(x-1)+f(x+1)-f(x)$.

**Middle sizes.** We first prove
$$
 TF_k(x)\ge \frac{0.7}{p}\binom mk\qquad(2\le k\le m-2). \tag{7}
$$
By complementation assume $k\le m/2$. For $k\le p/24$,
draw an ordered sample without replacement, conditioning on
the first $k-2$ entries. From the remaining $s=m-k+2$
elements the number of ordered distinct pairs with any
given sum lies between $2s-p-1$ and $s$. Indeed intersect
the set with its reflection about half that sum, losing
at most one diagonal point. Thus the transformed conditional
probability is at least $(3s-2p-2)/(s(s-1))>0.7/p$
since $s\ge(0.98-1/24)p$. Average and multiply by $\binom mk$.

For larger $k$ use the uniform discrepancy estimate
$$
 \left|F_k(x)-\binom mk/p\right|\le \binom{k+a}{a}
 \quad(0\le k\le m). \tag{8}
$$
At a nonzero frequency $h$ the generating product over all
nonzero weights is
$\prod_{u=1}^{p-1}(1+z\zeta^{hu})=(1+z^p)/(1+z)$,
where $\zeta=\exp(2\pi i/p)$. Dividing out the $a$ deleted
factors bounds the absolute coefficient of $z^k$ by the
coefficient in $(1-z)^{-a-1}$, since $k<p$. Fourier
inversion gives (8). For $p/24<k\le m/2$,
$$
 \binom{k+a}{a}/\binom mk
 \le ((k+a)/m)^k\le 0.52^k.
$$
Consequently the relative loss in (7) is at most
$3p(0.52)^{p/24}<0.3$. This last expression decreases
for $p\ge331$ and the endpoint bound already follows by
using exponent 13. This proves (7).

**Paying for the mandatory sizes.** Each size class contains
a size in $[r+1,m-r-1]$ since this interval has at least $q$
elements. Put $k=r+1\le m/2$. By (7) the middle contribution
to (6) in each class is at least $0.7\binom mk/p$.
For the two tails, the difference between $TF_j$ and $F_j$
has magnitude at most $4\binom{j+a}{a}$ at size $j\le r$
by (8), and the same bound at size $m-j$.
The total possible loss is bounded by
$$
 8\sum_{j=0}^r\binom{j+a}{a}
 =8\binom{k+a}{k-1}.
$$
Relative to $\binom mk/p$ this is at most
$$
 \frac{8pk}{m-k+1} \left(\frac{k+a}{m}\right)^{k-1}. \tag{9}
$$
For $k>p/24$, (9) is at most
$17k(0.52)^{k-1}<0.7$ since $k\ge14$.
For $3\le k\le p/24$ it is at most $9k(0.06)^{k-1}<0.7$.
For $k=2$ use $(2+a)/m\le(2/331+1/64)/0.98<0.023$
in (9), giving less than $18(0.023)<0.7$.
Thus every entry in (6) exceeds its lower bound.

At the root, summing over sizes gives Fourier coefficient
one at every nonzero frequency by setting $z=1$ above.
So the true total at zero exceeds that at each nonzero
residue by one. Formula (6) decreases it by two.
This proves nonuniqueness. Both families have full support
since (6) exceeds the lower bounds, while for the true counts
the ordered pair lower bound and (8) directly give $F_k(x)>0$
for $2\le k\le m-2$ after complementation. Hence this sharpness result
concerns recovery of counts alone.

## 6. Exact sizes near the entropy scale

For #287 the much shorter rows where the prime is large
compared with the number of cofactors are particularly relevant.
Here is a size-specific version of the
[interval mixing argument](rows.md#2-a-deletion-resistant-interval-of-cofactors).
We use its dissociated sets and its estimate for the middle
block. The earlier conclusion for independent fair bits alone
would not justify conditioning on an exact size.

Let $L=\log M$, $u=\log L$, and let $b$ be the least integer
such that the reciprocal subset sums of $[1,b]$ take at least
$M$ distinct rational values. Put $W=b/L$, $H=cb$ and
$T=\exp(\gamma W)$ as in that argument. Fix $0<\delta<1/2$
and write $\eta=\delta(1-\delta)$. Take $c$ sufficiently
large depending on $\delta$ and $\gamma>0$ sufficiently small.
For large $M$, consider
$$
 M/(1.1H)\le p\le M/H,\qquad
 J=[\lceil m_0/p\rceil,\lfloor M/p\rfloor],\quad
 2\le m_0\le 0.46 M.
$$
This includes the range of first denominators of interest,
since $m_0\le M/e+1$ follows from the integral bound
$1\le\sum_{j=m_0}^M1/j\le\log(M/(m_0-1))$.

**Exact-size estimate.** Outside $O_\delta(M e^{-\eta T/4})$
primes, after *any* at most $\lfloor\eta T/4\rfloor$
deletions from $J$, every size $\delta m\le k\le(1-\delta)m$
on the $m$ remaining sites satisfies, uniformly in $x$,
$$
 F_k(x)=\frac{\binom mk}{p}(1+O_\delta(e^{-2\eta T})). \tag{10}
$$
In particular all these sizes work at zero and at any residue
needed to compensate for specified inclusions on the deleted sites.

**Inputs.** The [entropy estimates](rows.md#1-entropy-estimates-and-short-rows)
give $u/(\log u)^2\ll W\ll u$. In particular $T$ exceeds
every fixed power of $u$ and we can take $T<L^{1/4}$.
We have $p>M/L^2$, $n\asymp H$ and $J$ contains the integers
in $[0.51H,0.94H]$. Choose two sets of cofactors with distinct
rational subset sums within each, in $[0.51H,0.55H]$ and
$[0.84H,0.94H]$. Their sizes can both be at least $2L/\eta$
by the localization argument there.

Use also the [middle block estimate](rows.md#a-middle-block-without-small-outer-denominators)
for the products $j=rs$ of primes
$60L\le r\le66L$ and $cW/100\le s\le cW/90$.
They occupy $[0.60H,0.74H]$ and number $o(H)$ by prime
counting. Except at $O(M\exp(-c_1 LW/u))$ primes, for
every $h\ne0\bmod p$,
$$
 \sum_{j\text{ in block}}\|h w_j/p\|^2>2T.
$$
Residues inside $\|\cdot\|$ use integer representatives and
the norm denotes distance to the nearest integer. These
are the only earlier analytic inputs needed here.

**A biased sample.** Use independent bits with probability
$\alpha=k/m$ of inclusion. Before deleting sites, let $\rho_p$
be the probability that two independent samples on one of
the two outer sets have equal sums modulo $p$. Their probability
of equal rational sums is at most
$(1-2\eta)^{2L/\eta}\le M^{-4}$. A nonzero rational difference
has numerator of log size $O(H)$ on clearing the lcm through
$\lfloor H\rfloor$, hence $O(H/L)$ prime factors in the band.
Thus for each set and each fixed bias
$\sum_p p\rho_p\ll_\delta 1+MH/L$.
By Markov's inequality, $p\rho_p\le e^{\eta T/2}$ for both sets
outside $O_\delta(M e^{-\eta T/4})$ primes, simultaneously
for the $O(H^2)$ possible biases. Here $\log H=O(u)=o(T)$.
Deleting one site increases collision probability by a factor
at most two by expanding the squared norm of the mixture of
two translates. After the allowed deletions we have
$p\rho_p\le e^{\eta T}$.

**The size frequency.** For $\theta\in\mathbb R/\mathbb Z$
a single factor has modulus
$$
 |1-\alpha+\alpha e^{2\pi i(\theta+h w_j/p)}|
 \le e^{-8\eta\|\theta+h w_j/p\|^2}.
$$
This follows by squaring and using
$|\sin\pi t|\ge2\|t\|$. To bound the shifted energy uniformly,
reserve the disjoint pairs $2i,3i$ with
$0.552H\le2i\le0.556H$. Their upper members lie in
$[0.828H,0.834H]$, so the pairs avoid all three sets above.
At least $H/1000$ intact pairs remain for large $M$.
Since $3w_{3i}=2w_{2i}$, three times one phase minus twice
the other equals $\theta$ modulo one. Cauchy–Schwarz gives
a contribution at least $\|\theta\|^2/13$ per pair.

For $h\ne0$ the unshifted middle energy after deletions
exceeds $2T-\eta T/16$. If the surviving middle block has
size $b'$, the shifted energy there is at least half the
unshifted energy minus $b'\|\theta\|^2$, by the triangle
inequality and squaring. Since $b'=o(H)$, the reserved pairs
pay for that loss. Thus the product over the middle and
reserved sites has modulus at most $e^{-4\eta T}$.

For either outer set the sum over $h$ of squared Fourier
magnitudes at fixed $\theta$ is at most $p\rho_p$ by Parseval.
Indeed conditioning on each sum residue and inserting a
unit phase for the size only decreases its absolute mass.
By Cauchy–Schwarz the sum over nonzero $h$ of absolute
magnitudes for the entire sample is at most $e^{-3\eta T}$,
uniformly in $\theta$. Invert in both variables. The zero
frequency in the residue gives the binomial size probability
divided by $p$. The error is at most $e^{-3\eta T}/p$.
The chosen size is a mode of this binomial law and has
probability at least $1/(m+1)$. Since $\log m=o(T)$,
conditioning proves (10).

**Consequence for integer recovery.** Fix $0<\epsilon<1$.
Use (10) with $\delta=\epsilon/8$, choosing $c$ and $\gamma$ after this choice. In this band, outside the
same exceptions, take $1\le d\le\eta T/4$, $r\ge0$ and
$1\le q\le(1-\epsilon)(n-d)$. Then $q+2r+d\ge n$ is again
necessary and sufficient for uniqueness. When it fails,
at any one chosen node and residue the ordinary count summed
over sizes can take at least $\lfloor e^{\eta T}\rfloor+1$
distinct integer values across compatible tables.

Indeed, at a node with $m$ remaining sites take the size $k$
nearest $m/2$ in a given class. Then $\min(k,m-k)\ge(m-q)/2$
and $m\ge q+2r+1$, so $k$ belongs to the middle and
$\min(k,m-k)\ge4\delta m$. It maximizes $\binom mk$ within
the class. Write $Z=\binom mk/p$. For every size in the class
within $[\delta m,(1-\delta)m]$ the error from its uniform
mean is $O_\delta(e^{-2\eta T}Z)$ by (10).
The sum of all counts outside that range is at most
$Z\exp(-\Omega_\epsilon(m))$. Indeed the binomial coefficients
there are exponentially smaller than $\binom mk$ by the
successive ratios between $\delta m$ and $2\delta m$, and
$\log p=O(L)=o(m)$. The same bound holds for their uniform
means. Thus the error from uniformity for the whole class
is $O_\epsilon(e^{-3\eta T/2}Z)$, and the true surplus over
the mandatory count includes at least $(1-o(1))Z$ from size $k$.

For any nonzero shift $s$ and integer $0\le t\le e^{\eta T}$
replace every class vector $f$ at every node by
$$
 f+t(\tau_s f+\tau_{-s}f-2f).
$$
This changes each entry by $o(Z)$, preserves the lower bounds,
and respects (1), totals and reflection. At the selected
node and residue $x$ there exists an $s$ with nonzero
second difference of the ordinary count at $x$. Otherwise
summing over $s$ gives $p$ times that count equal to $2^m$,
impossible for odd $p$. Vary $t$ with this $s$ fixed.
This proves the assertion. All the counts remain positive,
so ambiguity here does not produce a false conflict.

## 7. What remains

At 331 the rational tables rule out any argument based only
on the linear inequalities of §1 for any single $q\le6$.
The certificates make no claim about combining several
moduli with a shared table of totals. For integer
parity splits at order three the problem in §2 remains beyond
the norm bound in §3. The sharp integer examples in §§5–6 do
not force a different answer on a joint inclusion request.
None of these results controls mandatory adjacent omissions
throughout the remaining range of maxima in #287.
