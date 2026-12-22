# A color-sensitive lower bound and a limitation of moment methods

David Rosa · Erdős problem 1186 · 22 December 2026

## Results

Let $A(n;k)$ minimize the number of monochromatic $k$-term progressions
in a two-coloring of $[n]$. Count each start and positive step once.
Let $\delta_k=\liminf_{n\to\infty} A(n;k)/n^2$.

**Theorem 1 (computer-assisted).** $\delta_4>1/300$.

**Theorem 2.** On intervals of arbitrary length there are random
colorings with three-wise independent fair colors and no monochromatic
five-term progression of any power-of-two step. More generally one can
have $(2^{r+1}-1)$-wise independence and avoid such progressions of
length $3\cdot2^r-1$, for every $r\ge1$. Section 5 extends the obstruction
to many odd parts as well.

The [whole-host bound](windows.md) only uses how many monochromatic
progressions a host must contain. Here a chain can contribute even when
it has none. We charge a positive cost to a two-against-two split and
pay for that cost globally through correlations. Theorem 2 explains why
this approach with just pair correlations and dyadic steps cannot work
at length five. The asymptotic order for growing $k$ remains open.

The starting point is [Dano's work on 1186](https://github.com/DanoTom/erdosexploration1/blob/7ee074b92320ad7bb97305f1d03d0f17cf997d4e/DRAFT_PROOF.md)
([review](https://erdosproblemaday.com/submission/mj72zs)), which gives
$\delta_4>1/459$. We use its four-sign identity, residue decomposition
modulo six, and idea of checking a rounded triangular factor by diagonal
dominance. We change the weight, minimize the remaining cost jointly on
three scales and use a separate midpoint certificate. The two programs
below suffice to verify Theorem 1 independently of Dano's certificate.

## 1. Splitting the count

Write $f(x)\in\{-1,1\}$ for the colors. On a four-term progression
of step $d$, let $I$ indicate monochromaticity, $E$ indicate an even
number of positive signs, and $P$ be half the sum of all six unordered
pair products. Then $4I=E+P$, by squaring the sum of the signs.
With $t=d/n$ put

$$
W(t)=\tfrac{11}{10}(1-4t)_+,\qquad
C_t=W(t)E+4(1-W(t))I.
$$

Thus $4I=C_t+W(t)P$. The residual cost $C_t$ takes values
$0,W(t),4-3W(t)$ according as the split is 3–1, 2–2 or 4–0.
In particular it is nonnegative even where $W>1$.

We prove the following estimates for every sequence of colorings. All
sums are over four-term progressions inside the interval.

$$
\liminf n^{-2}\sum C_t>1715/100000,\qquad
\liminf n^{-2}\sum W(t)P\ge-284/100000-143/(60\cdot2700).
$$

Adding and dividing by four gives more than $1/300$.

## 2. A finite chain computation

Partition the positive steps uniquely into triples $d,2d,4d$ where
$v_2(d)\equiv0\pmod3$. The set of base steps has density
$\sum_{j\ge0}2^{-3j-1}=4/7$. For any bounded Riemann integrable
function of $d/n$ on $[0,1]$ the normalized sum over these base steps
tends to $4/7$ times its integral. Indeed, truncate the valuation sum,
use periodicity for the finite part and bound the tail by counting
multiples of a power of two.

For a binary word of length $l$, sum $C_{ht}$ over all its four-term
progressions of relative step $h=1,2,4$. Let $F_l(t)$ be the minimum
over all words. On intervals avoiding the three interior breakpoints
$1/4,1/8,1/16$, the function is concave, being a minimum of affine
functions. Thus its endpoint chord is a lower bound, including on
closed intervals with a breakpoint at an endpoint.

The residue chains of $[n]$ modulo $d$ contain every progression of
the triple exactly once. For $1/(l+1)\le t=d/n\le 1/l$, the sum of
their costs divided by $n$ is at least

$$
((l+1)t-1) F_l(t)+(1-lt) F_{l+1}(t).
$$

The coefficients count chains of each length, divided by $n$.
Use endpoint chords on these intervals for $6\le l< T=256$.
Assign shared endpoints to just one interval, which does not affect the
limiting integral. Above $1/6$ discard the nonnegative costs. For $0\le t\le1/T$ use
disjoint blocks of length $b\le T$ inside each chain. There are at least
$n/b-d$ full blocks in total. Thus we can integrate $(1/b-t)$ times
the chord of $F_b$ on this last interval.

[dyadic.py](../code/dyadic.py) verifies the first estimate in §1.
For each endpoint the program minimizes by remembering the preceding
12 bits, sufficient for step four. Initially every history has zero
cost. At position $i$ (zero-based), append either bit, charge only
steps $h$ with $3h\le i$ for progressions ending there, and keep the
smaller total at each new history. Hence initial padding never affects
a cost. Induction proves the recurrence. At $t=1/s$ the scale factor
is $10s$, and at zero it is ten. All costs in the recurrence are
nonnegative integers after scaling, bounded in total by
$3(T+1)\cdot40T$, well inside signed 64-bit arithmetic.

The integrals of products of linear functions use rational arithmetic.
Before multiplying by $4/7$ the main part is about $0.028640298$ and
the last interval contributes about $0.001379947$ with $b=62$.
The program compares the full rational value directly to $1715/100000$.

## 3. Quadratic estimate

For $h=1,2,3$ and $0\le x,y\le1$ let $a=\min(x,y)$,
$b=\max(x,y)$ and $z=(b-a)/h$. Define

$$
K_h(x,y)=\frac{W(z)}{4h}\sum_{i=0}^{3-h}
\mathbf1\{a-iz\ge0,\ b+(3-h-i)z\le1\}.
$$

Each summand corresponds to a pair occupying positions $i,i+h$.
On a pair of integers $u,v$ with $h\mid u-v$, its contribution to
the ordered-pair kernel is $hK_h(u/n,v/n)$ after summing over $i$.
The factor $1/4$ comes from counting the unordered pair twice.
We may include diagonal terms and allow starting at zero at a total
cost $O(n)$, since only $O(n)$ pairs are affected.

Divide $[0,1]$ into $M=2700$ equal cells with midpoints $x_j$.
Replace each kernel by its value at the two cell midpoints.
For fixed $h$ the absolute error divided by $n^2$ is at most the
integral of the absolute kernel error plus $o(1)$. Indeed each
congruence class pair has a Riemann sum limit and the proportion
$1/h$ cancels the factor $h$. The integrands are bounded with only
finitely many line segments of possible discontinuity.

Each indicator times $W$ in the definition of $K_h$ is nondecreasing
up to the other coordinate and nonincreasing thereafter in either
variable. Moving toward the other coordinate weakens both endpoint
constraints and decreases the distance. Thus each one-dimensional
section has total variation at most $2\cdot11/10$. For a function of
variation $V$, integrating absolute deviation from cell midpoints costs
at most $V/(2M)$ by using variation separately on each half-cell.
Apply this first in one coordinate and then in the other, also for
sections at grid midpoints. The total error is at most

$$
\frac{2\cdot11}{10M}\sum_{h=1}^3\frac{4-h}{4h}
=\frac{143}{60M}.
$$

For the midpoint form let $g_{jr}$ be the average sign in cell $j$
on integers of residue $r$ modulo six. Each group has size
$n/(6M)+O(1)$. Put $B_h=(K_h(x_i,x_j)/M)_{ij}$ and let $P_h$ average
over residues congruent modulo $h$. The normalized midpoint sum equals,
up to $o(1)$,

$$
\frac1{6M}g^\top\left(\sum_{h=1}^3 B_h\otimes P_h\right)g.
$$

Here $P_1$ projects to constants and $P_2P_3=P_3P_2=P_1$ by the Chinese
remainder theorem. On the common orthogonal decomposition the spatial
matrices are $B_1+B_2+B_3$, $B_2$, $B_3$ and zero. The third is positive
semidefinite since it is proportional to a triangular kernel
$(1-4|x-y|/3)_+$, the normalized overlap of intervals of length $3/4$.
Section 4 bounds both other nonzero matrices below by
$-(284/100000)\,\mathrm{Id}$. As $\|g\|^2\le6M$, this proves the second
estimate.

## 4. Integer matrix check

[spectrum.py](../code/spectrum.py) uses reflection about $1/2$.
All the matrices commute with reversal since reflection sends $i$
in the kernel sum to $3-h-i$. For a symmetric or antisymmetric vector,
the action on the first half is given by the upper left block plus or
minus the upper right block with columns reversed.

For each of the four blocks add $284/100000$ to the diagonal and
multiply by $Q^2$, where $Q=2700\cdot90000$. The resulting matrix $A$
is integral. In units of $1/(2M)$ for coordinates, with integer gap
$D$, each valid term in $B_h$ is
$11(2Mh-4D)_+/(80M^2h^2)$. This gives the integer formula in the code.
All denominators divide $Q^2$. The entries of each scaled kernel before
combining blocks have magnitude at most $Q^2\cdot 11/(10M)$.

A floating-point Cholesky calculation only proposes an integer factor
$L$. The test checks $|L_{ij}|\le30000000$ and verifies in integers
that $A-LL^\top$ has positive diagonal strictly exceeding the sum of
absolute off-diagonal entries in each row. This implies positive
definiteness by diagonal dominance. Each dot product has absolute
sum at most $1350\cdot30000000^2$, safely below $2^{63}-1$ even after
the subtraction. Row sums use Python integers. The check therefore
does not require trusting floating-point eigenvalues.

## 5. Why low moments stop working

Here is the precise restriction on the method. Suppose a count on
$[n]$ is split among arithmetic chains, with nonnegative weights on
the target progressions inside each chain. For each chain use a
pointwise lower bound by a real multilinear polynomial in its signs
of degree at most $s$, including an arbitrary constant. The polynomials
may be different on every chain. Then use any valid global estimate
on their sum. If each chain separately admits an $s$-wise independent
fair coloring avoiding the target progressions it carries, this scheme
cannot prove a positive bound. Indeed each polynomial has expectation
at most zero in that chain's distribution. The same holds under
independent fair signs, since the nonconstant monomials have zero mean.
Thus the global polynomial sum is nonpositive on average under uniform
coloring. No consistency between the local distributions is needed.

This applies to §2–3 with degree two, since each chain contributes a
constant lower bound for its residual plus quadratic pair terms.

**Proof of Theorem 2.** On $[0,2^m)$ write the bits of $x$ as $x_j$,
least significant first. Use the color bit

$$
f(x)=\sum_{j=0}^{m-r-1}x_j x_{j+1}\cdots x_{j+r}+P(x)\pmod2,
$$

where $P$ has independent fair coefficients on all squarefree monomials
of degree at most $r$ (including the constant). The case $r=1$ uses the
adjacent-bit formula for the [Rudin–Shapiro sequence](https://oeis.org/A020985)
with a random affine function added. For related run lengths see
[Sobolewski](https://arxiv.org/abs/2204.05287).

The evaluations of $P$ on fewer than $2^{r+1}$ distinct inputs are
independent fair bits. To see this, any nonempty set annihilating the
sum of evaluations of every such monomial must have at least $2^{r+1}$
points. For $r=0$ it must have even size. Otherwise it contains at least
two points by the constant test. Split at a bit on which they differ.
Multiplying tests on the remaining variables by that bit or its
complement gives annihilation up to degree $r-1$ on each nonempty side.
Induction gives the claim, hence full row rank of the evaluation map.
Adding a fixed function preserves independence.

At step $2^v$ the low $v$ bits stay fixed and the integer quotient $\lfloor x/2^v\rfloor$
runs through consecutive integers. Any $3\cdot2^r-1$ of these contain
two consecutive aligned blocks of size $2^r$. Within either block the
bits $v,\ldots,v+r-1$ run through the whole cube, with all others
fixed. The sum of the color bits modulo two selects the coefficient
of the product of those $r$ free bits. Its contribution from $P$ is
constant between blocks. The other contribution is $x_{v-1}+x_{v+r}$
with a missing lower bit treated as zero. The upper bit exists since
both blocks fit, and toggles between blocks. Thus one sum is odd,
excluding monochromaticity. Restrict to any desired interval length.

**More odd parts.** Fix $r\ge1$ and integers $B,L\ge1$ with
$(k-1)B<2^L$. Write $D=\sum_{i=0}^r\binom Li$, taking out-of-range
terms as zero. If

$$
2LB\,2^{3L+D+1-\lceil k/2\rceil}<1,
$$

then arbitrary interval lengths admit $(2^{r+1}-1)$-wise independent
fair colorings avoiding monochromatic $k$-term progressions of every
step $2^v b$ with $1\le b\le B$. In particular for $r=1$ we may take
$B=\lfloor 2^{k/12}\rfloor$ for sufficiently large $k$, using the
least possible $L$. This blocks pair-based chain estimates even with
exponentially many allowed odd parts. For fixed $r$ the analogous
choice $B=\lfloor 2^{c_r k^{1/r}}\rfloor$ works for small enough
$c_r>0$, since $L=\log_2 B+O(\log k)$ and $D=O_r(L^r)$.

For the proof take $2L$ independent tables of fair bits indexed by
$L$-bit words, with independent entries. On nonnegative integers form
the color bit by adding modulo two, over starts $j\ge0$, the table
with index $j\bmod 2L$ evaluated on bits $j,\ldots,j+L-1$, minus its
value on the zero word. Extend binary expansions by zeros. Only finitely
many summands are nonzero. We will fix tables working even after
adding any polynomial $P$ of degree at most $r$ on any finite prefix
of bits.

In a progression of the indicated step the integer quotient $\lfloor x/2^v\rfloor$ increases
by $b$ and spans less than $2^L$. Thus there is a consecutive segment
of length $\lceil k/2\rceil$ with all bits at and above $v+L$ constant.
Bits below $v$ are also fixed. The $L$ middle bits form distinct
words on this segment. Up to an additive constant only tables with
starts $v-L+1$ through $v+L-1$ matter. One may include negative starts
by padding zeros below bit zero if the same convention is used to
define the coloring. Here we omit negative starts. The table at $v$
appears only once in the varying part. Conditional on the other tables,
its entries at the segment words are independent. Subtracting a
common zero-word entry has no effect on monochromaticity.

A segment test up to a common bit is specified by the phase of $v$,
the number of omitted starts, $b$, the initial bits in the window
from $v-L+1$ through $v+2L-2$, and the restriction of $P$ to the middle
bits. The last has at most $2^D$ possibilities. For $v\ge L-1$ there
are $2L$ phases, and smaller $v$ add at most $L-1$ cases. Thus the
number of tests is at most $(3L-1)B\,2^{3L-2+D}\le2LB\,2^{3L+D}$.
Each succeeds in being monochromatic with probability
$2^{1-\lceil k/2\rceil}$. The stated condition gives tables avoiding all
such tests by the union bound. Now add the random polynomial as before.

These obstructions concern a class of local inequalities. They allow
longer progressions at other steps and supply no counterexample to the
positive density guaranteed by van der Waerden's theorem.
