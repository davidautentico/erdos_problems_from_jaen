# Can rational collision counts certify a prime-row request?

David Rosa · Partial result for Erdős #287 · 24 December 2026

A prime $p>\sqrt M$ forces the selected multiples $jp$ in a
representation of one with maximum denominator $M$ to have
$\sum 1/j=0\bmod p$. Avoiding two adjacent omissions can require
some of those multiples to be present. We study how the collisions
of **rational** reciprocal subset sums constrain such requests
after reduction modulo $p$.

**Result.** The rational energy lower bound detects the uniform
mixtures of the [Fourier note](fourier.md) in a range of precisions.
However, for almost all primes in a short band there are other
integer tables giving the wrong answer to **every** prescription
that requires an inclusion. They have full support and slightly
*more* collision energy than the actual modular counts at every
node. Both classes can agree with the true counts modulo a large
power of $p$. We can also require the correct phase and high
relative accuracy at any prescribed set of frequencies of the
size in §1. For fixed deletion depth this persists at all shifts formed
from short signed lists of sites (§6). The proof uses a
signed convolution which increases
energy while preserving nonnegativity after deletions.

## 1. Statement

Let $X$ be large, $L=\log X$, and $b$ the least index such that
the reciprocal subset sums on $[1,b]$ take at least $X$ distinct
rational values. Write $W=b/L$. By the
[entropy estimates](rows.md#1-entropy-estimates-and-short-rows),
$W\to\infty$ and $W\ll\log L$. Fix $0<\delta<1$ and put
$$
 N=\lfloor(1-\delta)b\rfloor,\quad
 X/(2b)<p<X/b,\quad J=[C,N],\quad n=|J|.
$$
Take $1\le d\le(\log N)/512$ and choose $C=\lceil N/4\rceil$
or one more so $m=n-d$ is even. This is the cofactor interval
for first denominator $(C-1)p+1$ and maximum $M=Np+1$.
For large $X$ we have $p>\sqrt M$.

At node $A\subseteq J$, $|A|\le d$, choose each element of
$J\setminus A$ independently with probability $1/2$. Let
$R_A$ be the law of the resulting rational reciprocal sum,
and $K_A$ its law in $\mathbb F_p$. Use the normalized energies
$$
 \rho_A=\sum_{x\in\mathbb Q} R_A(x)^2,\qquad
 E_A=\sum_{x\in\mathbb F_p}K_A(x)^2.
$$
They are the probabilities that two independent sums agree.
Always $E_A\ge\rho_A$. For integer tables divide counts by
$2^{n-|A|}$ before measuring energy.

Write $w_i=1/i\bmod p$ and $v(T)=\sum_{i\in T}w_i$.
Use the [parity and deletion equations](fourier.md#1-which-data-are-tested).
At every node keep nonnegative integer counts by residue and
parity of size, with true class totals and complement symmetry. Require
the counts to dominate the true contributions of all subsets of size or complementary
size at most $r$, where $0\le r\le m/4$. The ordinary counts are
their sum and the signed counts their difference. An inclusion
of $T\subseteq A$ and exclusion of $A\setminus T$ calls for
a positive ordinary count at $-\sum_{i\in T}1/i\bmod p$.

**Theorem.** For all but $o(X/(bL))$ primes in the band there
is no nonempty zero subset, and simultaneously at all nodes
$$
 \rho_A\le E_A\le(1+X^{-\delta/2})\rho_A . \tag{1}
$$
Nevertheless the following tests admit tables with strictly
positive counts in both classes everywhere. Let
$Z=\exp(\gamma W)$ for a sufficiently small fixed
$\gamma>0$ depending on $\delta$. Choose *any* set $S$ of
at most $\exp(Z)$ nonzero frequency pairs $\{h,-h\}$.
Take $0<\tau\le1/2$ and an integer $k\ge1$ with
$$
 k\log p+\log(1/\tau)\le m\log2-6\log p. \tag{2}
$$
Then the competing tables can satisfy all of the following
at every node, with $U_A$ their normalized ordinary law.

* The class counts agree entrywise with the true counts modulo
  $p^k$. This gives all the corresponding power moments modulo
  $p^k$, including the signed vanishing conditions (M) modulo $p$.
* At every checked frequency the ratios of proposed to true
  transforms, both ordinary and signed, are real and in
  $[1-\tau,1]$.
* The energy satisfies
$$
 1<\frac{\sum_x U_A(x)^2}{E_A}\le1+\tau . \tag{3}
$$

We may also impose the **same upper bound** as in (1),
$\sum_x U_A(x)^2\le(1+X^{-\delta/2})\rho_A$.

For example take $k=1$ and $\tau=2^{-m/2}$. The error in (3)
can be exponentially small even when the prescribed frequency
budget exceeds every fixed power of $\log X$. In fact $Z$
exceeds every power of $\log L$ by the cited entropy estimates.
The selection may depend on the row, the prime and the desired
prescription.

The precision exponent remains sharp to leading order for this
test with fixed $\tau$. The construction works up to
$k=m\log 2/\log p-O(1)$, whereas $p^k>2^{m-1}$ forces the
counts by the class totals at depth $d$ and then by the edges.
Here $m/\log p\to\infty$. This refers to requiring entrywise
congruence, equivalently all moments by the Vandermonde
determinant on the residues.

## 2. Excess collisions and the uniform reference

The [short-row estimate](rows.md#1-entropy-estimates-and-short-rows)
gives at most $X^{1-\delta+o(1)}$ distinct rational sums on
$[1,N]$, and at most $X^{1-\delta+o(1)}$ primes in our band
admit any nonempty zero subset. Cauchy–Schwarz gives
$\rho_A\ge X^{-1+\delta-o(1)}$ uniformly.

For a shift $z\in\mathbb Q$ write
$C(F,z)=\sum_x F(x)F(x-z)$, reducing $z$ modulo $p$ when $F$
is modular. We will use $z=0$ and one shift $z=1/D$ with
$D=O(N\log N)$ fixed independently of $p$. Then
$$
 0\le C(K_A,z)-C(R_A,z),\qquad
 \sum_{p\ \mathrm{in\ band}}(C(K_A,z)-C(R_A,z))\ll W. \tag{4}
$$
Indeed, for each ordered pair of rational sums with difference
other than $z$, clear $D\operatorname{lcm}(1,\ldots,N)$.
The resulting nonzero integer has log magnitude at most $O(N)$
by the prime number theorem. It has $O(N/L)$ prime factors in
the band. Sum with the probabilities of the ordered pairs.
The rational equalities are retained at every prime.

There are at most $(d+1)n^d=X^{o(1)}$ nodes. Thus, outside
$X^{1-\delta/2+o(1)}$ primes, each difference in (4) is at
most $\tfrac12 X^{-\delta/2}\rho_A$ at both shifts throughout the tree.
This proves (1), since there are order $X/(bL)$ primes by the
prime number theorem.

**What the new bound rules out.** The old normalized ordinary
reference $(1-t)K_A+t/p$, $0<t\le1$, has energy
$$
 E_A-t(2-t)(E_A-1/p).
$$
A mass-preserving perturbation of sup norm $o(t/p)$ changes
this by $o(t/p)$ by expanding the square. Since $1/p=o(\rho_A)$,
for $t\ge 2X^{-\delta/2}$ the rounded mixture fails the
rational bound for large $X$ on these primes. This includes the
corresponding uniform constructions in
[§§4 and 6 of the Fourier note](fourier.md#4-short-rows-and-the-precision-threshold)
when their rounding estimates and this lower bound on $t$ hold.
For much smaller $t$, (1) alone need not detect the loss.

## 3. Increasing energy by a signed convolution

Write $\tau_z F(x)=F(x-z)$ and
$\mathcal L_z=2I-\tau_z-\tau_{-z}$. Choose
$$
 a=\lfloor(\log N)/16\rfloor,\qquad B=48a,\qquad
 \lambda=2^{-2a-4}.
$$
Let $q=\operatorname{lcm}(1,\ldots,3a)$ and take $D$ a multiple
of $q$ in $[0.80aN,0.90aN]$. This is possible since
$q=\exp((3+o(1))a)=o(N)$. For every $i=a,\ldots,3a$ the
cofactor $D/i$ lies in $J$ and has weight $iz$ for $z=1/D$.
Use the operator
$$
 G=I+\lambda\left(\mathcal L_z-
                 \frac{\mathcal L_{Bz}}{2B^2}\right). \tag{5}
$$
It is symmetric, has mass one and commutes with the edges.
It is not a probability kernel. The second difference at the
longer shift is needed to prevent negative counts near the ends.

**Positivity lemma.** For every allowed deletion, $GR_A$ is
nonnegative, and hence so is $GK_A$.

It suffices to check the block of weights $iz$ just chosen,
since convolution with the other fair bits preserves
nonnegativity. Let $I'$ be the surviving indices in $[a,3a]$,
$H=\sum_{i\in I'}i$, and $f(x)$ the number of subsets of $I'$
with integer sum $x$. We have removed at most $a/16$ sites for
large $X$. Interpret (5) with unit shift on this block.
At $f(x)>0$ the two negative contributions cost at most
$2\lambda 2^{2a+1}<1$. We only need to treat holes with a
neighbor in the support.

First $f$ is positive throughout $[7a,H-7a]$. In the reserved
interval $[a,2a]$, every integer between $7a$ and $11a$ is
the sum of three disjoint pairs. Split it into three integers
differing by at most one. For each desired pair sum there
are at least $a/6-O(1)$ disjoint unordered pairs of distinct
indices before deletions, by intersecting $[a,2a]$ with its
reflection and halving. We can avoid all deletions and any
four previously used sites. Each unused site outside the
reserved interval has weight at most $3a$, so adjoining all
of them extends the covered interval by their total. The
resulting right endpoint exceeds $H/2$ for large $a$, since
the reserved sum is at most $(3/2+o(1))a^2$ and
$H\ge(4-3/16)a^2$. Reflect the coverage by complementation.

Hence by symmetry at a remaining hole it suffices to treat
$-1\le x<7a$. We have $f(x-1)+f(x+1)=O(a^7)$ by the size
bound on those subsets. In contrast $f(x+B)\gg a^{18}$.
Split $x+B$ as evenly as possible into 18 pair sums, each
between $2.6a$ and $3.1a$ for large $a$. Each has $\gg a$
choices in the reserved interval even after avoiding the
deletions and at most 34 already chosen sites. A resulting
subset is counted at most $36!$ times. Therefore
$$
 f(x+B)+f(x-B)\ \ge\ 2B^2(f(x-1)+f(x+1))
$$
for large $a$. This proves positivity at every hole.

**Gain.** For any real vector $F$ on the residue group,
$\langle F,\mathcal L_z F\rangle=\|F-\tau_zF\|_2^2$.
Telescoping gives
$\|F-\tau_{Bz}F\|_2\le B\|F-\tau_zF\|_2$. Hence
$$
 \langle F,(G-I)F\rangle
 \ge \tfrac12\lambda\|F-\tau_zF\|_2^2. \tag{6}
$$
The rational sums all lie in $[0,2]$ for large $X$ by the
harmonic sum on $J$. Translating by $3Dz$ gives disjoint
supports. By the same telescoping inequality,
$\rho_A-C(R_A,z)\ge\rho_A/(3D)^2$. Equations (1) and (4)
now give $E_A-C(K_A,z)\ge E_A/(30D^2)$ for large $X$.
In particular, with $\nu=N^{-8}$,
$$
 \langle K_A,(G-I)K_A\rangle\ge 10\nu E_A. \tag{7}
$$
Indeed $\lambda/(30D^2)\gg N^{-8}$ with ratio tending to
infinity. This gain will pay for a uniform positive floor and
the changes at checked frequencies.

## 4. Correcting selected frequencies

Take $\widehat F(h)=\sum_x F(x)e^{2\pi\mathrm i hx/p}$.
Write $S^\pm$ for the union of the selected pairs. In fact the
construction works under the more general hypotheses
$$
 \max_A\sum_{h\in S^\pm}|\widehat K_A(h)|\le \nu^2,\qquad
 k\log p+\log(1/\tau)\le\alpha m\log2-5\log p, \tag{8}
$$
where $\alpha=1-|S^\pm|/(p-1)$ is the unchecked fraction.

**Why the stated budget works.** The
[middle block argument](rows.md#a-middle-block-without-small-outer-denominators)
with parameter $X$ and fixed $c=1-\delta$ gives
$|\widehat K_A(h)|\le e^{-2Z}$ at every $h\ne0$, apart from
$o(X/(bL))$ primes, uniformly over our deletions. To clarify
the small value of $c$, only the middle block is needed here,
without either dissociated outer set. Its products of primes
from $[60L,66L]$ and $[cW/100,cW/90]$ lie between
$0.60cb$ and $0.74cb$ and thus in $J$. In that proof the
product of the column primes has log asymptotic to $cW/900$.
The saving in the record length per retained row follows
for any fixed positive $c$ by choosing $\gamma$ sufficiently
small compared with $c$, since $\log\log L=o(W)$. As there,
we can also ensure $Z<L^{1/4}$. The exception count
$X\exp(-\Omega_\delta(LW/\log L))$ suffices, and
$d\le\sqrt Z$ eventually. Thus $|S|\le e^Z$ gives the first
bound of (8), and $(1-\alpha)m=o(1)$ gives the second by (2).

**Real profiles.** Normalize both class counts by the total
number of subsets, so each class has mass $1/2$. Let $D_A^-$
be the true normalized signed difference. Write $u(x)=1/p$
and let $P_S$ denote Fourier projection onto $S^\pm$.
For $\theta=\tau/2$ take as ordinary and signed profiles
$$
 F_A=(1-\theta)K_A+
 \theta\left((1-\nu)(I-P_S)GK_A+\nu u\right),\qquad
 H_A=(1-\theta)D_A^- . \tag{9}
$$
The normalized edges use $(I\pm\tau_{w_i})/2$. Thus these
profiles have the right totals, reflections and edges. The
checked ratios are $1-\theta$. The operator norm of $G-I$
on Euclidean space is at most $6\lambda$ by (5), and its
Fourier multipliers have the same bound after subtracting one.
By inversion and (8),
$\|P_S GK_A\|_\infty\le 2\nu^2/p$.
Consequently $(F_A\pm H_A)/2$ dominate $1-\theta$ times
the true class profiles plus $\theta\nu/(4p)$ by positivity
in §3. At each deepest node the mandatory count divided by
$2^m$ is at most $2(2/3^{3/4})^m=o(\nu/p)$, since
$\sum_{j\le m/4}\binom mj\le(4/3)^m3^{m/4}$
and $\log p=o(m)$. We have spare room of at least
$\theta\nu/(8p)$ above each lower bound.

For energy, put $V_A=(1-\nu)(I-P_S)GK_A+\nu u-K_A$.
We have
$$
 \langle K_A,V_A\rangle\ge 7\nu E_A,\qquad
 \|V_A\|_2=o(\sqrt{E_A})
$$
uniformly. For the first bound use (7), the cost $\nu E_A$
of the dilution, the nonnegative uniform term and the
projection loss at most $2\nu^2/p\le2\nu^2 E_A$.
For the second use $6\lambda=o(1)$, $\nu=o(1)$, the
projection sup bound and $1/p\le E_A$.
Hence $F_A=K_A+\theta V_A$ has the required strict energy
gain with room for an error $o(\theta\nu\sqrt{E_A})$ in
Euclidean norm. We now realize such an approximation while
preserving integrality and the class residues.

## 5. Rounding through all deletions

At a fixed deepest node $A_0$, take the two class profiles
$2^{m-1}(F_{A_0}\pm H_{A_0})$ in count units. They are symmetric
about $v(J\setminus A_0)/2$ since $m$ is even. Prescribe
each class to have its true entries modulo $p^k$.
We use the [rounding lemma (3)](fourier.md#3-integer-rounding-with-unequal-frequency-tolerances)
after centering. With positive tolerances $b_h$ on the
$t=(p-1)/2$ representative frequencies of geometric mean $G_0$,
it gives symmetric integer vectors of the specified residues
and totals with Fourier errors bounded by
$$
 O\left(p^k\sqrt{p\log p}\ p^{(t+1)/(2t)}b_h/G_0\right)
$$
in each class. We need unusually small errors where transport
might amplify them.

Write $\zeta=e^{2\pi\mathrm i/p}$. Define
$$
 M_h=\max\left(1,\max_{j\in J,\ \pm}
 \frac{2}{|1\pm\zeta^{h/j}|}\right)^d .
$$
Each deepest-node exchange has multiplier the quotient of
two corresponding factors. Thus $M_h$ bounds transport of
each ordinary or signed frequency to any other deepest node
in at most $d$ exchanges. Its mean logarithm is
$O(d\log(2N))=o(\log p)$. Indeed for a uniform representative
frequency each factor has probability $O(y+1/p)$ of magnitude
at most $y$ for $0<y\le1$, by the equally spaced nonzero grid
and reflection. No factor has magnitude below $1/p$. Integrate
the union bound $\min(1,O(N e^{-s}))$ for the probability of
$\log M_h/d>s$ up to $\log(2p)$.

On checked frequencies put
$$
 c_h=\min(1,2^m|\widehat K_{A_0}(h)|,2^m|\widehat D_{A_0}^-(h)|).
$$
All entries in this minimum are positive. Take $b_h=c_h/M_h$
on checked pairs and $b_h=2^m/M_h$ otherwise. By the
[mean logarithm bound (2)](fourier.md#2-a-mean-bound-for-the-logarithms)
for each sign, the sum of $-\log c_h$ on the checked pairs
is $O(t\sqrt N)$. Its hypotheses hold since $N^{10}<p$.
We conclude
$$
 \log G_0\ge\alpha m\log 2-O(\sqrt N+d\log(2N))
           =\alpha m\log 2-o(\log p).
$$
In the last expression the equality refers to the displayed
lower bound. By (8) the rounding error is at most
$\tau p^{-4+o(1)} b_h$ in each class. The centered transforms
are real by symmetry. On checked frequencies the error in
either part is at most $2\tau p^{-4+o(1)}c_h$, less than
the relative margin $\tau/2$ times the true magnitude. This
preserves the required ratios at $A_0$ and hence at all nodes
by the edges.

The [integer transport lemma](requests.md#1-transport-and-rounding)
gives the exact totals, reflections, edges and residues at
all nodes. At every deepest node the normalized Fourier
errors for either part are at most $O(\tau p^{-4+o(1)})$,
by the factor $M_h$. The same bound in sup norm follows
by inversion, and then at shallower nodes by the normalized
edges. This is $o(\theta\nu/p)$, so positivity and the lower
bounds hold at depth $d$ and propagate upwards. The ordinary
error in Euclidean norm is $o(\theta\nu/\sqrt p)$, hence
$o(\theta\nu\sqrt{E_A})$. Expanding the square in (9) gives
a gain at least $10\theta\nu E_A$ for large $X$, and the
relative change is $o(\theta)$ by the second estimate on
$V_A$. This proves (3) under (8).

For the extra upper bound in the main theorem use
$\tau'=\min(\tau,X^{-\delta/2}/3)$ in the construction. This
increases $\log(1/\tau)$ by at most
$(\delta/2+o(1))\log p$. The margin from (2) to (8) absorbs
this change for $|S|\le e^Z$. By the factor $1/2$ reserved
in §2, the energy relative to $\rho_A$ is now at most
$(1+\tfrac12 X^{-\delta/2})(1+X^{-\delta/2}/3)
\le 1+X^{-\delta/2}$ for large $X$.

**Which frequencies can be left unchecked?** Condition (8)
also allows checking almost every frequency for a suitable
choice of the unchecked set. At $A_0$, exclude the pairs
where $\log(2^m|\widehat K_{A_0}(h)|)>(m\log2)/3$ or
$\log M_h>(m\log2)/3$. By the two mean bounds of this section
their fraction is $O(N^{-1/2}+d\log(2N)/N)=o(1/W)$.
At every remaining pair the normalized ordinary transform
is at most $2^{-m/3}$ at every deepest node by transport,
and at all others by the edges. Thus their entire sum is
$o(\nu^2)$. With fixed $\tau$ and $k=1$ we may check all
but $O(1/W)$ of the pairs by leaving out enough additional
pairs to meet (8) with $\tau'$ for the upper energy check.
The example with nearly
all pairs checked uses a particular placement. The theorem for
$|S|\le e^Z$ works for **every** placement.

**Converse.** Even at our larger deletion depths, an unchecked
fraction $o(1/W)$ forces the true ordinary table for every
placement. We give the one-node argument of
[the Fourier note](fourier.md#4-short-rows-and-the-precision-threshold)
since its statement used $d=o(W)$. If the ordinary discrepancy
at $A_0$ in count units is nonzero, dividing by $p^k$ gives a
nonzero integer vector of total zero. Its nonzero Fourier
coordinates are conjugate algebraic integers. None vanishes
since the only rational relation among $1,\zeta,\ldots,\zeta^{p-1}$
up to scaling is the all-ones relation. Their product has
absolute value at least one. On checked pairs the discrepancy
before division is bounded by $\tau 2^m|\widehat K_{A_0}(h)|$,
and elsewhere by $2^{m+1}$. Taking logs, pairing conjugates
and using the mean logarithm estimate above gives
$$
 k\log p+(1-\alpha)\log(1/\tau)
 \le\alpha m\log 2+O(1+\sqrt N). \tag{10}
$$
This is impossible for $\alpha=o(1/W)$ since $m\asymp LW$.
Equality of the tables at $A_0$ propagates to all nodes.

More generally if $Q=k\log p+\log(1/\tau)$ satisfies
$\log p=o(Q)$ and $Q=o(m)$, the **least unchecked fraction
allowing a false positive for some placement** is asymptotic
to $Q/(m\log2)$. The lower bound follows from (10) since
$\log(1/\tau)=o(m)$. For the upper bound leave out the exceptional
pairs above and enough others so that
$\alpha m\log2\ge Q+6\log p$, rounding up by at most one pair.
The exceptional fraction $o(1/W)$ is negligible here. Apply (8),
including the replacement by $\tau'$ for the upper energy check.

## 6. Simultaneous comparisons at nonzero offsets

For fixed $d$ the obstruction survives many additional lower
bounds. Let $h\ge1$ satisfy
$$
 h=o(N/\log N),\qquad h\log(eN/h)=o(L).
$$
For instance take $h=\lfloor L/(\log\log L)^3\rfloor$ using
the [bounds on $W$](rows.md#1-entropy-estimates-and-short-rows).
At each node compare correlations at **all** rational shifts
$$
 t=\sum_{i\in H}\epsilon_i/i,\qquad
 H\subseteq J\setminus A,\quad |H|\le h,\quad
 \epsilon_i\in\{-1,1\}.
$$
Include the empty sum. With the hypotheses of §1, outside
$o(X/(bL))$ primes, we can require simultaneously
$$
 C(R_A,t)\le C(K_A,t)<C(U_A,t)
 \le \min\big((1+\tau)C(K_A,t),(1+X^{-\delta/2})C(R_A,t)\big). \tag{11}
$$
This strengthens the conclusion for fixed depth. The Fourier
set can still be chosen arbitrarily within the budget of §1.

**Real correlations.** Fix the bits on $H$ to realize $t$
as the difference of the two sums. If the remaining sums
agree the desired offset occurs. The remaining law has energy
at least $\rho_A$ because convolution with a probability
measure cannot increase the Euclidean norm. Hence
$C(R_A,t)\ge4^{-h}\rho_A$. The number of choices including
signs is at most $\exp(O(h\log(eN/h)))=X^{o(1)}$. Thus the
prime averaging of §2 works for all these shifts, clearing
the lcm as before. In particular
$$
 C(K_A,t)\le (1+\tfrac12 X^{-\delta/2}) C(R_A,t)
$$
outside the stated exceptions, since $4^h=X^{o(1)}$.

Choose $a$ sufficiently large but **fixed** for the positivity
lemma with $d$ deletions, and $q=\operatorname{lcm}(1,\ldots,3a)$.
Use all primes $s$ with
$0.80aN\le qs\le0.90aN$. Their number $J_0$ is
$\asymp_a N/\log N$ by the prime number theorem. For each
take the operator $G_s$ of (5) with $D=qs$. The block consists
of all multiples of $s$ in $J$, including the weights of §3
since $q/i$ is integral for $a\le i\le3a$. The blocks are
disjoint for large $N$ since their primes are of order $N$.
Let $\bar G$ be the average of these operators.

Fix one block and write $R_A=F*P$ on the rationals, where
$F$ is its law and $P$ that of all the other sites. The
support of $F$, after scaling by $s$, consists of sums of
reciprocals with indices at most $q/(0.80a)$, a fixed bound.
For a shift whose chosen $H$ misses this block, $t$ and
all sums from $P$ have denominators prime to $s$. In a
difference equal to $t$, the two contributions from $F$
must be equal. Indeed, after multiplication by $s$ their
difference belongs to a fixed finite rational set, and only
zero in that set reduces to zero modulo a sufficiently large
$s$. The same reasoning applies with one contribution from
$G_sF$, since the extra scaled shifts are just
$\pm 1/q,\pm B/q$. Thus with
$C(F_1,F_2;t)=\sum_x F_1(x)F_2(x-t)$,
$$
 C(R_A,t)=\|F\|_2^2 C(P,t),\qquad
 C(R_A,G_sR_A;t)=\langle F,G_sF\rangle C(P,t).
$$
There is a fixed $\beta>0$ depending only on $a$ such that
$\langle F,G_sF\rangle\ge(1+\beta)\|F\|_2^2$.
Use (6) on the rationals. A nonzero finitely supported law
cannot be invariant under a nonzero translation, and after
scaling by $s$ there are only finitely many possible laws
and one fixed translation $1/q$.

For the at most $h$ blocks met by $H$ we still have
nonnegative cross correlations by the positivity lemma. Since
$h=o(J_0)$ the average satisfies
$$
 C(R_A,\bar G R_A;t)\ge(1+\beta/2) C(R_A,t).
$$
Both laws are nonnegative, so reduction modulo $p$ preserves
this lower bound. Combining it with the upper estimate for
$C(K_A,t)$ gives
$$
 C(K_A,\bar G K_A;t)\ge(1+\beta/3) C(K_A,t)
$$
for large $X$. Symmetry of the operator makes the same statement
true with the two laws interchanged.

**Transfer to integer counts.** Repeat (9) and the rounding of
§5 with $G$ replaced by $\bar G$ and with the accuracy parameter
$$
 \tau_0=4^{-h}\min(\tau,X^{-\delta/2}/3)/100,\qquad
 \theta=\tau_0/2.
$$
The extra cost $h\log4+\log100=o(\log p)$ still fits in (8).
The positivity and rounding arguments use only the nonnegativity
of $\bar G K_A$, the uniform operator bound and (8).
Relative to the simple convex combination
$Y_A=(1-\theta)K_A+\theta\bar G K_A$, the resulting $U_A$
has a uniform floor, a projection correction and rounding.
In particular
$$
 U_A\ge (1-\theta)K_A+\theta(1-\nu)\bar G K_A
$$
entrywise since $\theta\nu/p$ dominates both errors at every
node. Thus by nonnegativity the ratio $C(U_A,t)/C(K_A,t)$
is at least
$$
 (1-\theta)^2+
 2\theta(1-\theta)(1-\nu)(1+\beta/3)>1
$$
for large $X$ since $\theta,\nu\to0$. For the reverse estimate
$\|U_A-K_A\|_2\le 3\theta\sqrt{E_A}$ by (9), the operator
bound and rounding. Expanding the correlation and applying
Cauchy–Schwarz bounds the change by $10\theta E_A$ for large
$X$. Since $E_A\le2\rho_A$ and
$C(K_A,t)\ge4^{-h}\rho_A$, this costs less in relative terms
than $\min(\tau,X^{-\delta/2}/3)$. This proves (11).

## 7. Exact experiments and the reverse error

Run from the repository root with Python 3.10 or later

~~~sh
python3 -B problems/287/code/energy.py
python3 -B problems/287/code/fourier.py
~~~

The [energy checker](../code/energy.py) performs three
independent finite comparisons. None extrapolates the size of
the asymptotic threshold.

* On $[4,15]$ use units of $1/360360$. The 4,096 subsets have
  2,624 distinct rational sums. There are 7,808 ordered equal
  pairs and no pairs at difference one unit. For the 1,033
  primes from 10,000 to 20,000, the total excesses at shifts
  zero and one unit are 478,112 and 1,212,875 ordered pairs.
  The code counts by residues and separately by divisibility
  of integer differences, as in (4). In 939 rows no nonempty
  subset gives zero. The $t=1/4$ mixture of §2 falls below
  the rational energy in all 1,033 rows.
* For integer weights 16 through 48, $B=400$ and
  $\lambda=2^{-36}$, (5) preserves nonnegativity after all
  40,920 four-site deletions, hence also fewer deletions by
  convolution. This finite instance uses different parameters
  from the asymptotic lemma. Omitting the long shift correction
  always gives a negative entry at $-1$. The code packs
  coefficients into base $2^{96}$, shifts the origin by $B$,
  and scales by $2B^2/\lambda$. Every scaled coefficient has
  absolute value below $2^{95}$ by the displayed integer check
  in the code. Adding $2^{95}$ in every digit therefore lets
  its high bit test nonnegativity without carrying or borrowing.
* For the [449 table](fourier.md#7-a-finite-ordinary-test-at-449)
  the proposed ordinary energy exceeds the **true modular energy**
  at all 742 nodes. The smallest ratio, at the root, is
  $84184387890742797748/84140160051133544723>2001/2000$.
  The [separate verifier](../code/fourier.py) checks the moments,
  ten ordinary Fourier bounds and the single false rejection of
  joint inclusion of 16 and 48. This example tests the lower
  bound alone on energy.

There is also a simple reason that the lower bound cannot
resolve the [longer rows](fourier.md#5-longer-rows-and-a-linear-number-of-necessary-checks).
Choose the constant $c$ there large enough to have a
[dissociated outer set](rows.md#2-a-deletion-resistant-interval-of-cofactors)
with at least $4\log_2 X$ elements. Each rational sum after
at most $d$ fixed deletions has probability at most $2^d/X^4$,
by conditioning outside that set. Thus the rational energy is
less than $1/p$, which every modular probability law attains
or exceeds. The false rejection construction there survives the
lower bound without modification.

The examples concern information supplied to a local test.
They do not realize the requested inclusions by the gap clauses
of other rows. No representation of one or exclusion of all
remaining maxima in #287 follows.
