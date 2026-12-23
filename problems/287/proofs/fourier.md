# How many Fourier magnitudes certify a prime-row request?

David Rosa · Partial result for Erdős #287 · 23 December 2026

For a prime $p>\sqrt M$, the multiples $jp$ in a representation
of one with maximum denominator $M$ must have
$\sum 1/j=0\bmod p$. Avoiding consecutive omissions can impose
several inclusions at once. We ask whether one can decide which
inclusions work by checking integer count tables at a selected
set of Fourier frequencies.

**Results.** We count frequencies in conjugate pairs. Selection
may use the entire row, before the desired prescription is known.

* In short reciprocal rows there need be no nonempty zero subset.
  Even with every power moment of both parity classes given modulo
  $p^k$, a table with full support can pass the checks at almost
  all frequencies. In a growing range of $k$ we determine, to
  leading order, the fraction of frequencies that can be left
  unchecked before a wrong answer becomes possible (§4).
* In longer rows every prescription through any fixed depth $d$
  can work in truth. For any fixed $0<\kappa<1/3$, every selection
  of at most $\kappa(p-1)/2$ frequency pairs can still admit a
  table rejecting exactly one such prescription. This holds even
  with the moments of each class correct through degree $p-2$
  modulo $p$ (§5).
* At $449$ the false conflict can survive all ten pairs from
  the first ten odd multipliers of the frequency in the
  [previous example](requests.md#4-a-finite-check-at-449) (§7).

The two asymptotic examples even allow checks on **both** the
ordinary and signed transforms. They persist with the correct
phase and exponentially small relative errors on the selected
frequencies in the ranges of §6. They are obstructions to the
listed local tests. Neither construction makes the requests
mandatory in the full denominator problem.

## 1. Which data are tested?

Use [the parity test](moments.md#1-the-test). In an interval
$J\subset[1,p-1]$ of $n$ cofactors write $w_i=1/i\bmod p$,
$v(T)=\sum_{i\in T}w_i$. At node $A\subset J$, $|A|\le d<n$,
count subsets of $J\setminus A$ by their sum residue and
cardinality parity. The true even and odd counts are
$K_A^e,K_A^o$. Proposed integer counts $E_A,O_A$ must dominate
the counts of all subsets of size at most $r$ or complementary
size at most $r$, counting each subset once. Each class total
is $2^{n-|A|-1}$. Reflection about $v(J\setminus A)/2$ swaps
the classes when $n-|A|$ is odd and preserves them otherwise.
Use $U=E+O$, $D=E-O$ and $K^\pm=K^e\pm K^o$.
With $\tau_w f(x)=f(x-w)$ the deletion equations are
$$
 U_A=(1+\tau_{w_i})U_{A+i},\qquad D_A=(1-\tau_{w_i})D_{A+i}.
$$
Require also the signed moments (M) of the parity test. They
will follow from the stronger moment data in each application.
For $T\subseteq A$, including $T$ and excluding $A\setminus T$
requires a positive count at $(A,-v(T))$.

Write $\zeta=\exp(2\pi\mathrm i/p)$, $\widehat f(a)=\sum_x f(x)\zeta^{ax}$
and $t=(p-1)/2$. At each $a$ in a selected $S\subseteq[1,t]$ test
$$
 |\widehat U_A(a)|\le|\widehat K_A^+(a)|,\qquad
 |\widehat D_A(a)|\le|\widehat K_A^-(a)|. \tag{1}
$$
Checking the first inequality alone is the **ordinary test**.
The true transforms are $\prod_{i\in J\setminus A}(1\pm\zeta^{a w_i})$,
nonzero for $a\ne0$. Thus the ratios are independent of $A$ by
the edges. Checks made at several nodes simply use the union
of the frequencies.

For comparison, all ordinary bounds force $U=K^+$.
Indeed $U_A=K_A^+*g$ for a common integral symmetric kernel $g$
of mass one by [the integer parametrization](counts.md#1-what-the-equations-determine).
Parseval gives $\sum_x g(x)^2\le1$, forcing $g=\delta_0$.
An exact magnitude equality at even **one** nonzero frequency
would also suffice. Its square is a polynomial identity over
the rationals in a primitive $p$th root, so it holds at every
nonzero frequency by conjugacy. Section 6 quantifies how much
relative error the examples can tolerate.

**Transport facts.** We use the [integer transport lemma](requests.md#1-transport-and-rounding)
at a deepest node $B$, with $m=n-d$ even. Any two integer
reflection-invariant vectors there with the correct totals
extend uniquely for the totals, reflections and edge equations.
The inequalities and moment constraints are checked separately.
Each exchange
from one deepest node to another has sup norm at most $p$ on
each of $U,D$. The plus operator for replacing $i\in B$ by
$j\notin B$ has multiplier $(1+\zeta^{aw_i})/(1+\zeta^{aw_j})$.
The signed multiplier uses minus signs. Entrywise agreement
with truth modulo $p^k$ propagates, as do discrepancies that
are constant across residues modulo $p$. Constant discrepancies
give the correct moments through $p-2$ since $\sum_x x^h=0$
in the field for $0\le h<p-1$. Lower bounds at all deepest
nodes propagate upwards.

## 2. A mean bound for the logarithms

In both applications $J\subseteq[1,N]$, with $N\to\infty$ and
$N^{10}<p$. Uniformly for $I\subseteq[1,N]$ and either sign,
$$
 \frac1t\sum_{a=1}^t
 \left|\sum_{i\in I}\log|1\pm\zeta^{a/i}|\right|
 \ll \sqrt N. \tag{2}
$$

To see this use the real part of the logarithm series, truncated
at $R=N^4$. Its terms have the form
$\pm\cos(2\pi h x)/h$, $1\le h\le R$, with signs depending on
$h$ and the chosen series. At distance $u>0$ from the singularity
(zero or one half modulo one), summation by parts bounds the tail
by $O(1/(Ru))$, using the geometric sum. For $u<1/R$ one can
also use $O(1+|\log u|+\log R)$ by the harmonic sum and the
size of the logarithm. Over nonzero frequencies, $a/i$ permutes
the nonzero residues. The average error per site is
$O((1+\log R)/R)$. Indeed the ordered distances on the grid
are bounded below by a constant times their index divided by
$p$. Sum the logarithmic bound for the first $O(p/R)$ points
by comparison with its integral, then sum the reciprocal bound.
By symmetry the half-grid has the same average.

For the truncated polynomial bound its mean square by including
frequency zero in the sum of squares. Orthogonality leaves
$hj=\pm \ell i\bmod p$ with $1\le h,\ell\le R$, $i,j\le N$.
Since $2RN<p$, only $hj=\ell i$ is possible. For fixed $i,j$
the sum of $1/(h\ell)$ over these pairs is
$O(\gcd(i,j)^2/(ij))$. The total is
$$
 \ll\sum_{g\le N}\left(\sum_{u\le N/g}1/u\right)^2
 \ll \sum_{g\le N}(1+\log(N/g))^2\ll N .
$$
Cauchy–Schwarz and the tail estimate give (2).

## 3. Integer rounding with unequal frequency tolerances

Center the two classes at $v(J\setminus B)/2$ in field coordinates.
Consider one class with a symmetric real profile $f$ of the
required integer total. Prescribe symmetric residues modulo
$P=p^k$ with that total modulo $P$. For positive weights $b_a$,
$a=1,\ldots,t$, put
$$
 G=\left(\prod_a b_a\right)^{1/t},\quad
 L_0=p^{(t+1)/(2t)},\quad b_*=\max_a b_a .
$$
There is a symmetric integral rounding $F$ of the right total
and residues with
$$
 |\widehat{F-f}(a)|\ll P\sqrt{p\log p}\,(L_0/G)b_a . \tag{3}
$$
If we also prescribe exact zeros at a noncentral pair $\pm y$
where profile and residues both vanish, there is such a rounding
with
$$
 |\widehat{F-f}(a)|\ll Pp\,(L_0/G)^2 b_* b_a . \tag{4}
$$

**Proof.** The nonzero real Fourier coordinates of symmetric
integer vectors of total zero form a lattice of covolume $L_0^t$.
In the coordinates $h(i)=h(-i)$, $1\le i\le t$, the matrix has
entries $2\cos(2\pi ai/p)-2$ and Gram matrix
$p(I+2\mathbf1\mathbf1^T)$ by orthogonality. There exists a
nonzero such $h$ with
$|\widehat h(a)|\le 2(L_0/G)b_a$. Indeed a translate of the
box of these side lengths contains at least two lattice points
by volume averaging over a fundamental cell. Take their difference.

Every nonzero Fourier coordinate of $h$ is nonvanishing. Otherwise
its rational polynomial of degree at most $p-1$ would be a multiple
of $1+X+\cdots+X^{p-1}$ by irreducibility, impossible for a nonzero
vector of total zero. Hence the $t$ vectors
$h_i=(\tau_i+\tau_{-i})h$ for $1\le i\le t$ span the symmetric
total-zero space. A linear dependence would give a symmetric
convolution kernel supported away from zero and with all nonzero
Fourier coordinates zero. It must be constant, hence zero.
These generators have Fourier bounds $4(L_0/G)b_a$ and physical
sup norm at most $4(L_0/G)b_*$ by inversion.

Start with any admissible integer vector ignoring inequalities.
Choose compatible representatives on pairs and adjust the center
for the total. Express the difference from the desired profile
in the basis $P h_i$. Round coefficients independently to adjacent
integers with the original expectations and subtract the resulting
combination from the starting vector. At each frequency the error
is a sum of independent centered variables with respective range
lengths at most $4P(L_0/G)b_a$. The exponential bound for a
centered variable of range length $l$ is
$\mathbb E e^{sX}\le e^{s^2l^2/8}$, since the second derivative
of the log moment generating function is a tilted variance at
most $l^2/4$. Multiplying and optimizing in $s$ gives (3) with
positive probability by a union bound over $t$ coordinates.

With a prescribed pair choose $h_j(y)\ne0$, possible by
spanning. Replace the generators by
$h_j(y)h_i-h_i(y)h_j$ for $i\ne j$. These span the subspace
vanishing at the pair and have Fourier bounds at most
$32(L_0/G)^2 b_* b_a$. Choose the starting vector zero there.
Rounding coefficients in this new basis multiplied by $P$ to
the nearest integers gives (4) by summation. No assertion that
the generators span the full lattice over the integers is needed.

## 4. Short rows and the precision threshold

Let $X$ be large, $L=\log X$, and $b$ the least index for which
the reciprocal subset sums of $[1,b]$ take at least $X$ distinct
rational values. Write $W=b/L$. By the
[entropy bounds](rows.md#1-entropy-estimates-and-short-rows)
$W\to\infty$ and $W\ll\log L$. Fix $0<\delta<1$.
Use the [short rows](requests.md#2-short-rows-admitting-every-request-in-the-test)
with $N=\lfloor(1-\delta)b\rfloor$, $J=[C,N]$,
$C=\lceil N/4\rceil$ or one more to make $m=n-d$ even, and
$X/(2b)<p<X/b$. These rows occur with first denominator
$(C-1)p+1$ and maximum $Np+1$. Apart from $X^{1-\delta+o(1)}$
primes there is no nonempty zero subset. Use any remaining
prime, $1\le d=o(W)$ and $0\le r\le m/4$.

Give all power moments of each class modulo $P=p^k$, $k\ge1$.
This is equivalent to giving the entries modulo $P$ by the
Vandermonde determinant on $0,\ldots,p-1$. Write
$\alpha=1-|S|/t$ for the **unchecked fraction**.

**Recovery.** For any fixed $\epsilon>0$, if
$$
 \alpha m\log 2\le(k-\epsilon)\log p, \tag{5}
$$
the ordinary test forces $U=K^+$, so all support answers are
correct.

**Failure.** If
$$
 \alpha\big(m\log 2-(d+4)\log p\big)
 \ge(k+1+\epsilon)\log p, \tag{6}
$$
even both tests (1) allow strictly positive counts in both
classes at every residue and node. Thus every prescription
containing an inclusion is answered incorrectly at zero.

In particular for $k\to\infty$ and
$k\log p\le(1-\epsilon)m\log2$, the transition in the
unchecked fraction is at
$$
 (1+o(1))\,\frac{k\log p}{m\log2}
$$
uniformly over the choice of frequencies. With $k=1$ the
largest fraction one can omit while still forcing all answers
is of order $1/W$. Indeed $m\asymp LW$ and $\log p\sim L$.
Thus even inspecting a fixed fraction arbitrarily close to one
can leave every inclusion undecided for large enough rows.

**Proof of recovery.** If $U_B\ne K_B^+$, the integer vector
$(U_B-K_B^+)/P$ has total zero and every nonzero frequency is
nonvanishing as in §3. The product of its Fourier values over
all nonzero frequencies is a nonzero integer, being the product
of algebraic conjugates of an algebraic integer. Pairing complex
conjugates gives
$$
 t\log P\le\sum_{a=1}^t\log|\widehat U_B(a)-\widehat K_B^+(a)|.
$$
At checked frequencies use $2|\widehat K_B^+(a)|$, elsewhere
$2^{m+1}$ by nonnegativity and the total. By (2) this gives
$k\log p\le\alpha m\log2+O(1+\sqrt N)$, contradicting (5)
since $\sqrt N=o(\log p)$. Equality at $B$ gives equality at
all nodes by transport. This argument also applies to the signed
part if the signed bounds are tested.

**Proof of failure.** At $B$ use the uniform reference
$\mu=2^{m-1}/p$ for each class. Prescribe its true residues
modulo $P$, meaning the residues of the actual class counts.
For $a\in S$ put
$$
 c_a=\min(1,|\widehat K_B^+(a)|,|\widehat K_B^-(a)|).
$$
Take $b_a=c_a$ on $S$, and $b_a=Y=2^m/p^{d+4}$ off $S$.
By (2), $\log G\ge\alpha\log Y-O(\sqrt N)$. Hence (6) makes
the coefficient of $b_a$ in (3) tend to zero since
$L_0=p^{1/2+o(1)}$. Rounding each class gives (1) at $B$ and
therefore everywhere. Inversion bounds the class errors by
$o(Y)$ at $B$, hence by $o(p^dY)$ at any deepest node.
The uniform reference transports uniformly. These errors are
$o(\mu)$, and the total mandatory count is at most
$2(4/3)^m3^{m/4}=o(\mu)$ as in the short-row proof. Thus the
lower bounds and positivity hold, proving the claim.

## 5. Longer rows and a linear number of necessary checks

For each **fixed** $d\ge1$ we construct rows with the following
property. All prescriptions through depth $d$ work at zero.
For any $S$ with $|S|\le\kappa t$, for fixed $0<\kappa<1/3$,
a table obeying (1) and the other tests of §1 can reject
precisely one prescription at zero. This holds for
$0\le r\le L/(4\log W)$ with both classes correct in all power
moments modulo $p$ through degree $p-2$. The particular false
conflict can depend on $S$.

**Choice of row.** Use $L,b,W$ as in §4 and $H=cb$ with the
fixed $c\ge10$ sufficiently large for the
[interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors).
Take $N=\lfloor H\rfloor$, $J=[C,N]$ with the same parity
adjustment at $C$ as in §4, and $X/(2H)<p<X/H$.
Again the endpoints are $(C-1)p+1,Np+1$ and $p>\sqrt{Np+1}$.
The mixing lemma with parameter $X$ applies since $p>X/L^2$
eventually, $J$ contains $[0.51H,0.94H]$ and $d$ is fixed.
Outside $o(X/(HL))$ primes, every residue occurs after every
allowed deletion. The prime number theorem gives order
$X/(HL)$ primes in the band.

Let $s=\lfloor d/3\rfloor$, $l=2(s+d)-1$ and
$Q=\prod_{s<h\le s+d}(2h-1)$. Choose a small constant
$\lambda>0$ depending only on $d$ so that throughout
$l+\lambda<N/j<l+2\lambda$ the odd multiples of $j$ in
$J$ are precisely
$$
 B_j=\{(2h-1)j:s<h\le s+d\}.
$$
This is possible since $l/4-2s$ is $-1/4,1/4$ or $3/4$.
Use all primes $j$ in this interval, a family $\mathcal J$
of size $\asymp_d N/\log N$ by the prime number theorem.

For each $B=B_j$ put $V=v(J\setminus B)$, $x_0=-v(B)$,
$x_1=V-x_0=v(J)$, $y_0=x_0-V/2$. Require $x_0\ne x_1$,
no mandatory counts at these two positions and no other
$-v(T)$ there for $T\subsetneq B$. As in
[the previous construction](requests.md#3-longer-rows-and-a-prescribed-hole),
exclude primes dividing the rational numerators of
$$
 v(J)+v(B),\quad v(B)+v(R),\quad v(J)-v(R),\quad
 v(B\setminus T),\quad v(J)+v(T)
$$
where $R\subseteq J\setminus B$, $|R|\le r$, and $T\subsetneq B$.
Each sum is positive. Additionally exclude the primes for which
$$
 h Qj y_0=0,\pm1,\ldots,\pm N^3\bmod p\quad(1\le h\le N). \tag{7}
$$
Indeed $2Qj y_0=-Qj(v(J)+v(B))$ as a rational expression is
nonintegral. There is a prime $q\in(N/2,N]$ distinct from $j$
and exceeding $Q$, by the prime number theorem. The sole
multiple of $q$ is $q$ itself, outside $B$ since $j$ is a
distinct large prime. Its denominator cannot cancel.
Even after multiplication by $h$ the denominator $q$ survives
unless $q\mid h$. We may take $q$ distinct from $j$ and not
dividing $h$, since $h\le N$ and there are many primes in that
interval. Thus every exclusion uses a nonzero numerator of log size
$O_d(N\log N)$ on clearing $2N!$. Even after summing over $j$
there are at most $X^{1/4+o(1)}$ such numerators by the binomial
bound of the previous construction. The excluded primes are
$o(X/(HL))$. Fix any remaining prime before choosing $S$.

**Finding a request with many available frequencies.** Write
$\|x\|$ for distance to the nearest integer. Put
$\eta=N^{-1+1/(2d)}$ and
$$
 I=\{b'\in\mathbb F_p:|b'/p-1/2|\le\eta\},
 \qquad a=Qj b'\bmod p .
$$
Here and below field representatives in phase expressions are
in $[0,p-1]$. At both $a,3a$, every $i\in B_j$ has plus factor
of magnitude $O_d(\eta)$, since $Qj/i$ is an odd integer.
Fix $\xi>0$ small enough that $2\kappa+4\xi<2/3$.
Choose $\beta>1/2$ so that
$\{x\in[0,1]:|\cos(2\pi x)|\ge\beta\}$ has length
greater than $2\kappa+4\xi$, possible by continuity. Retain only
$b'$ with
$$
 |\cos(2\pi a y_0/p)|\ge \beta . \tag{8}
$$
For each $j$ at least $(2\kappa+3\xi)|I|$ choices remain for
large $X$. Indeed the mean of every fixed nonconstant
exponential at $a y_0/p$ has magnitude $O(1/(\eta N^3))$
by the geometric sum and (7), uniformly in $j$. Hence the
proportion satisfying (8) tends uniformly to the indicated
length. For example, approximate the interval indicator above
and below by continuous periodic functions with arbitrarily
small integral difference, then approximate these uniformly by
trigonometric polynomials.

For $h=1,3$ and $i\in J\setminus B_j$ put
$F_i(h)=|1+\zeta^{ha/i}|$. Over uniform $b'\in I$ we have,
for $0<u\le1$,
$$
 \Pr(F_i(h)<u)\ll_d u+N/p . \tag{9}
$$
If $j\mid i$, the quotient $i/j$ is even and bounded in terms
of $d$. Writing $z=ha/i$ gives $(i/j)z=hQ b'\bmod p$.
The right side divided by $p$ stays near a half integer while
the left would be near an integer if $z/p$ were near $1/2$.
Thus $F_i(h)$ is bounded below by a positive constant depending
only on $d$. Otherwise set $g=\gcd(i,hQj)$, $A=hQj/g$,
$D=i/g$, both of order $N$ since $g\mid hQ$. Then
$Dz=A b'\bmod p$. The event implies $|z/p-1/2|<u/4$ by
$2|\cos(\pi x)|\ge4|x-1/2|$ on $[0,1]$.
In each full block of $A$ consecutive integer $z$ the residues
of the integer $k$ in $A b'=Dz+kp$ run once modulo $A$.
Consequently $b'/p$ lies on a grid with step $1/A$ up to a
common translation and an error at most $D/p$ within the block.
At most $O(A\eta+1)$ points can be in $I$, also for a partial
block. The event is covered by $O(up/A+1)$ blocks. Dividing by
$|I|\asymp\eta p$ gives (9) since $A\eta\to\infty$.

Remove also the choices with any $F_i(h)<\gamma/N$ for
$i\in J\setminus B_j$ and $h=1,3$. By (9) and the union
bound this costs at most $\xi|I|$ for a sufficiently small
fixed $\gamma>0$ depending on $d,\xi$.

The set $S$ can be arbitrary. Call a frequency $a$ blocked
if either $a$ or $3a$ belongs to $\pm S$, so there are at
most $4|S|$ blocked frequencies. To bound the number of choices
lost to this rule, write
$$
 Z(a)=\sum_{j\in\mathcal J}\mathbf1_{Qj I}(a),
 \qquad \overline Z=|\mathcal J||I|/p\to\infty .
$$
For distinct $j,j'$ the intersection of $Qj I$ and $Qj'I$
has at most $(1+o(1))|I|^2/p$ elements, uniformly. Indeed
count $b',z\in I$ such that $j'z=j b'\bmod p$ by the same
block argument with $D=j'$, $A=j$. At most
$(|I|/j+2)(2j\eta+2jj'/p+2)$ pairs occur. This is
$(1+o(1))|I|^2/p$ since $j\eta\to\infty$ and $N^2=o(p)$.
Including the diagonal gives
$\sum_a(Z(a)-\overline Z)^2=o(p\overline Z^2)$ as
$\overline Z\to\infty$. Thus Cauchy–Schwarz bounds the sum
of $Z(a)$ over the blocked frequencies by
$(2\kappa+o(1))p\overline Z$. For some $j$ at least $\xi|I|$
choices survive all restrictions. Fix that $B_j$ and denote
the remaining choices by $\mathcal I$. Implicit constants in
what follows may also depend on $\kappa,\xi,\beta$.

**Averaging the real profiles.** At $B=B_j$ put $\mu=2^{m-1}/p$.
For each $b'\in\mathcal I$ take the profile
$$
 f_a(x)=\frac{\mu}{2}(1-z/z_0)^2(2+z/z_0),\quad
 z=\cos(2\pi a(x-V/2)/p),\quad z_0=\cos(2\pi a y_0/p).
$$
It is the [cubic profile](requests.md#3-longer-rows-and-a-prescribed-hole),
now with $|z_0|\ge\beta$. The mean is $\mu$, the only nonconstant
frequencies are $\pm a,\pm3a$ with coefficients $O(\mu)$ in
the normalized expansion, and none are checked. The only zeros
are $x_0,x_1$. Elsewhere $f_a\gg\mu/p^4$ by
$|z-z_0|\ge2\sin^2(\pi/p)$ and $2+z/z_0\ge2-1/\beta>0$.

Use the average over $\mathcal I$ for both classes. After
transport to **any** other deepest node each class is uniformly
$\mu(1+o(1))$. To prove it, suppose the destination introduces
$e$ new deletions in a set $R$, with $1\le e\le d$.
The signed part is zero. At each of the two frequencies the
ordinary multiplier has magnitude
$$
 \ll_d \eta^e\prod_{i\in R}F_i(h)^{-1}.
$$
By (9), the cutoff $\gamma/N$ and $|\mathcal I|\ge \xi|I|$,
the average over $\mathcal I$ of $F_i(h)^{-e}$ is
$O_d(\log N)$ for $e=1$ and $O_d(N^{e-1})$ for $e>1$.
Indeed sum over dyadic intervals from $\gamma/N$ to one, each
with probability $O_d(u)$ at upper endpoint $u$, then include
the bounded remainder. Hölder gives the same respective bounds
for the product of $e$ inverse factors. Thus the mean multiplier
magnitude is $o(1)$ since $\eta\log N\to0$ and
$\eta^e N^{e-1}=N^{-1+e/(2d)}\le N^{-1/2}$ for $2\le e\le d$.
This argument needs no independence among the new deletions.

**Rounding at the two holes.** Prescribe each class modulo $p$
by subtracting its true value at $x_0$ from every true entry.
The total is unchanged modulo $p$, and the prescribed vector
vanishes on the target pair by reflection. Apply (4) with
$P=p$, $Y=2^m/p^{d+8}$ and weights
$$
 b_a=Y^{-1/3}c_a\quad(a\in S),\qquad
 b_a=Y^{1/3}\quad(a\notin S)
$$
where $c_a$ is as in §4. By (2),
$\log G\ge (1-2\kappa)(\log Y)/3-O(\sqrt N)$.
As $\log p=o(m)$, $Pp(L_0/G)^2=o(1)$.
Thus the Fourier errors are $o(c_a)$ on $S$ and $o(Y^{2/3})$
elsewhere. This proves both inequalities (1) at $B$ and hence
everywhere. Inversion and transport bound the physical errors
by $o(p^dY^{2/3})=o(\mu/p^4)$ throughout the deepest nodes.
The total mandatory count is at most $X^{1/4+o(1)}=o(\mu/p^4)$
by the binomial bound in the prime selection. Both classes
therefore exceed their lower bounds except at the prescribed
zeros, where the mandatory counts vanish. Shallower nodes have
strict positivity since every node at depth $d-1$ has a child
other than $B$. The prime exclusions leave exactly the single
false conflict $(B,B)$ among all prescriptions at zero.

## 6. Requiring the right phase and high relative accuracy

An upper bound alone could accept a transform much smaller than
the true one. Consider the following stronger requirement for
both ratios at every checked frequency, with $0<\tau\le1$,
$$
 1-\tau\le\frac{\widehat U_A(a)}{\widehat K_A^+(a)}\le1,\qquad
 1-\tau\le\frac{\widehat D_A(a)}{\widehat K_A^-(a)}\le1. \tag{10}
$$
The ratios are real by reflection or by reducing to the deepest
node with even $m$ and centering. We can make them strictly
positive in the examples below.

**Short rows.** Condition (6) still yields false positives under
(10) if its right side is increased by $\log(1/\tau)$. Indeed,
use reference profiles for $c=e,o$ given at $B$ by
$$
 (1-\tau/2)K_B^c+(\tau/2)\mu.
$$
This mixture transports to the corresponding mixtures at all
deepest nodes. On checked frequencies both reference ratios are
$1-\tau/2$. In (3) the increased right side makes the coefficient
$o(\tau)$ instead of $o(1)$. The physical errors after transport
are $o(\tau\mu)$ while the surplus over each mandatory bound is
at least $(\tau/2)(\mu-o(\mu))$. Hence rounding preserves both
positivity and (10). For example take $k=1$ and any fixed
unchecked fraction $\alpha>0$. Then $\tau=2^{-\alpha m/2}$
works for sufficiently large rows.

In the other direction recovery under (10) holds with
$(1-\alpha)\log(1/\tau)$ added to the right of (5). Indeed
the difference in the norm argument is bounded by
$\tau|\widehat K_B^+(a)|$ at a checked frequency. In particular,
if $k\log p+\log(1/\tau)$ is much larger than $\log p$ but
$o(m)$, the transition is at unchecked fraction
$$
 (1+o(1))\frac{k\log p+\log(1/\tau)}{m\log2}.
$$
Here “much larger” means that the quotient tends to infinity.
The extra term $\alpha\log(1/\tau)$ distinguishing the two
criteria is then of lower order at the indicated scale.

**Longer rows.** The conclusion of §5 still holds under (10)
with $\tau=2^{-m/2}$. We give the additional estimates because
mixing the profile directly with the truth would fill its holes.

First, the averaged profile $f$ of §5 satisfies
$f(x)\gg\mu\eta^4$ at every $x\notin\{x_0,x_1\}$.
For either $u=x-x_0$ or $u=x-x_1$, multiplication by $u$
is a permutation. Among all $a$ at most $2c'\eta p+1$ have
$\|au/p\|<c'\eta$. There are at least $\xi|I|$ distinct
frequencies in the average, so for small fixed $c'>0$ at least
half obey both lower bounds. The cosine difference in the profile
is then bounded below in magnitude by a constant times $\eta^2$
by the product formula for the difference and the sine bound.
This proves the assertion.

Second, at every deepest node $A$,
$$
 \|K_A^+-2\mu\|_\infty=o(\mu\eta^4),\qquad
 \|K_A^-\|_\infty\le\mu\exp(-\Omega(m)).
$$
The first follows from the uniform error $O(e^{-T})$ in the
[interval mixing lemma](rows.md#2-a-deletion-resistant-interval-of-cofactors)
with $T$ growing faster than every power of $\log L$, then
convolution with the remaining sites. For the second, there are
$\gg m$ disjoint intact pairs $i,2i$ with $0.30N<i<0.40N$.
At every frequency the two corresponding signed factors, each
divided by two, have product of absolute values
$|\sin x\sin(2x)|\le4/(3\sqrt3)<1$ for some real $x$.
Fourier inversion and $\log p=o(m)$ give the estimate.

Put $b_0=1-\tau/2$. In place of $f$ use for each class $c$ the
following real profile at $B$.
$$
 f^c(x)=f(x)+b_0\left(
 K_B^c(x)-\mu+(K_B^c(x_0)-\mu)(f(x)/\mu-1)
 \right). \tag{11}
$$
It is symmetric, has unchanged total, and vanishes at both
holes by reflection. On $S$ the new ratios are exactly $b_0$
since $f$ has no checked frequencies. At $B$ the modification
is $o(\mu\eta^4)$ uniformly since $f=O(\mu)$. To check other
deepest nodes, the ordinary correction transports as
$$
 b_0\left(K_A^+-2\mu+
 (K_B^+(x_0)-2\mu)(f_A/\mu-1)\right),
$$
where $f_A$ is the ordinary transport of $f$, equal to
$\mu(1+o(1))$ there by §5. This correction is $o(\mu)$.
The signed correction starts with sup norm
$\mu\exp(-\Omega(m))$ and transport costs at most $p^d$
for fixed $d$, so it too is $o(\mu)$ everywhere.

Use the same residues and rounding (4) as in §5, now with
$b_a=Y^{-3/4}c_a$ on $S$ and $b_a=Y^{3/4}$ elsewhere.
Then $\log G\ge\tfrac34(1-2\kappa)m\log2-o(m)$ by (2).
On checked frequencies the error in each class is at most
$$
 c_a\exp\left(-\tfrac32(1-2\kappa)m\log2+o(m)\right)
 =o(\tau c_a)
$$
since $\kappa<1/3$. Thus (10) holds. Off $S$ the error is at
most $2^{3\kappa m+o(m)}$ by (4), so even after inversion and
transport at cost $O(p^d)$ it is $o(\mu/p^4)$ since $3\kappa<1$.
This proves the strengthened conclusion.

**A bound in the opposite direction.** Write $\sigma=|S|/t$.
For any table with $U\ne K^+$ and the class moments of §5, (10) requires
$$
 \log p+\sigma\log(1/\tau)
 \le (1-\sigma)m\log2+O(1+\sqrt N). \tag{12}
$$
In fact the ordinary discrepancy at $B$ has all moments through
degree $p-2$ zero modulo $p$. The corresponding moment matrix
has rank $p-1$ over the field by Vandermonde and its kernel
consists of constant vectors. Subtract an integer constant vector
so the discrepancy is divisible by $p$. This leaves the nonzero
Fourier coordinates unchanged. The original discrepancy had total
zero and was nonzero by transport, so none of these coordinates
vanishes. Apply the same product argument as in §4 with divisor
$p$, using (10) at checked frequencies and (2) to get (12).

## 7. A finite ordinary test at 449

Use $J=[11,48]$, $B=\{16,48\}$, $d=r=2$ and $p=449$.
Take the ten frequency pairs represented by
$$
 24,72,120,168,216,185,137,89,41,7 ,
$$
the least absolute residues of $24u$ for $u=1,3,\ldots,19$.
The [two integer rows](../code/fourier.txt) give $E_B,O_B$ in
order of distance $0,\ldots,224$ from the reflection center
297. They reject exactly the same request as the earlier
[449 example](requests.md#4-a-finite-check-at-449) while the
ordinary ratio at every listed frequency is **below one half**.
They retain the moments through degree 447 in each class and
all mandatory bounds. This finite assertion only tests the
ordinary magnitudes.

Run from repository root

~~~sh
python3 -B problems/287/code/fourier.py
~~~

The [checker](../code/fourier.py) uses the deletion verifier
in [moment_holes.py](../code/moment_holes.py) for all 742 nodes,
1,444 edges and 2,889 prescriptions. It recovers the proposed
table from the root after lifting the two supplied vectors.
At $B$ reflection makes the centered transforms real. Machin's
formula and the alternating arctangent series enclose $\pi$.
The degree-41 Taylor polynomial for cosine (zero odd coefficients)
with argument of absolute value below four has error below
$10^{-24}$. The checker uses rational arithmetic and bounds
the total error after scaling each cosine by $10^{22}$ and
truncating by two integer units per cosine. The largest certified
ratio is at most $450/1000$.

For discovery I used a linear program in centered cosine
coefficients with zeros at the checked frequencies, fixing
the target hole and successively adding violated positivity
inequalities from other nodes. I then rounded in the prescribed
classes modulo 449. To reduce the errors at checked frequencies
I changed reflected pairs by multiples of 449 with compensation
at the center, using lattice reduction and nearest-plane rounding.
The [optional discovery script](../code/fourier_search.py) reproduced
the supplied integers in 14 linear programming rounds using
Python 3.12.4, NumPy 2.5.5, SciPy 1.18.1 and fpylll 0.6.4.

~~~sh
VECLIB_MAXIMUM_THREADS=1 python3 -B problems/287/code/fourier_search.py
~~~

Numerical choices can vary by platform. Only the supplied integers
and the exact inequalities enter the finite proof.

These obstructions concern inference from the specified count
tables. They leave open how to force adjacent omissions for every
remaining maximum in #287.
