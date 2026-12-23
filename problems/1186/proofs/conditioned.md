# Conditioning on external hits and coupling two windows in Erdős #1186

David Rosa · Partial result · 23 December 2026

A test is a five-term arithmetic progression in $[n]$ of positive
step. Its hit indicator $H_i$ records whether it is monochromatic in
a two-coloring. Write $A(n;5)$ for the minimum of $\sum_i H_i$ and
$\delta_5=\liminf A(n;5)/n^2$. A host is an arithmetic progression
of length 178 through 185. Write $Z_W$ for the sum of hits inside
host $W$ counting relative steps 1 through 44.

## 1. Results and scope

The [earlier construction](pair.md) matches triple probabilities but
has a negative formal square and fails an inequality obtained by
multiplying a window minimum by an external hit. We study the global
second-order constraints separately. Here agreement is on singles
and pairs. Section 7 explains the difficulty with triples.

**Theorem 1.** There is a common table of first and second moments of
all tests with the following properties.

1. On any family of at most eleven tests the table comes from a
   probability law on actual two-colorings of $[n]$. The law may
   depend on the family.
2. On the full set of tests the table comes from a probability law
   on Boolean hit vectors. In particular its moment matrix including
   the constant is positive semidefinite.
3. For each host separately there is even a law on the full Boolean
   vector with the same table and $Z_W\ge6$ almost surely. Thus for
   each test $i$, including external tests, the table satisfies

$$
L((Z_W-6)H_i)\ge0,\qquad L((Z_W-6)(1-H_i))\ge0,
$$

where $L$ evaluates polynomials through degree two using the table
and $H_i^2=H_i$. These are the minimum constraints conditioned on a
hit and on a miss, without dividing by a possibly zero probability.
The table also satisfies $L((Z_W-6)(Z_V-6))\ge0$ for every two hosts.

The sum of first moments divided by $n^2$ tends to

$$
\frac{89891996707529}{798809066890689855}<1.12533\cdot10^{-4}.
$$

Consequently any lower bound on $\sum_i H_i$ derived solely from
these requirements on the table is limited by this cost. The
six-hit support condition is deliberately stronger than the counting
rules on shorter hosts. Six hits need not occur there in real
colorings. For length 185 the [previous search](joint.md#1-three-overlapping-windows)
reports the six-hit minimum. The new feasibility and separation
results require no assumption about that search. The ceiling applies
to a method only. It gives no upper bound for $\delta_5$ and leaves
open whether this method beats the earlier linear ceiling
$5.707\cdot10^{-5}$.

**Theorem 2.** On the support used below, the two windows
$[1,185]$ and $[12,196]$ at $n=196$ give two sets of 64 tests with 56 in
common. For pairwise independent Boolean indicators of common
marginal $p$ on their union, the sharp minimum $p$ for at least six
hits in **each** set almost surely is the positive root of

$$
23p^2+427p-42=0,
$$

between 0.097844979 and 0.097844980. The sharp one-set minimum is
$2/21$. Thus even after conditioning and global positivity there is
a strict gap to a common law for two overlapping windows. Sharpness
here concerns the two Boolean count constraints only.

Section 6 repairs the two-window failure with a larger marginal.
It gives sharp thresholds for two hosts and obstructions for
three actual windows.

## 2. Support and global second moments

For a test of step $t$ let $r$ be the exponent of 11 in $t$, and $f$
the least nonnegative residue of its start modulo $11^r$. Its label
is the set of residues $(i-f)/11^r\pmod {11}$ over its five points
$i$. In a host of step $d$, call a test primary if its relative step
$j$ is prime to 11 and $j\le44$. Keep a test exactly when

* its label is $C=\{0,2,5,8,10\}$, and
* it occurs as a primary test of at least one host.

Set every other indicator to zero. On kept tests use the moments of
independent Bernoulli variables with $p=2/21$. This proves global
positivity. In each host at least 64 primary tests have label $C$.
Indeed, for each length $m$ enumerate the sets
$\{a,a+j,\ldots,a+4j\}\bmod 11$ for $0\le a<m-4j$ and the primary
multipliers above. Each of the 55 possible labels occurs at least
64 times. An arbitrary host translates the labels and multiplies
by a unit, permuting them.

For a fixed host choose 64 of these tests. Replace their independent
bits by a uniform six-subset with probability $608/609$, and the
whole set with probability $1/609$. Keep this block independent of
the remaining bits. The marginal and pair probability within the
block are
$$
\frac{608\binom6s+\binom{64}s}{609\binom{64}s}=p^s
\quad(s=1,2).
$$
This gives the required full-vector law for that host. The same
replacement works simultaneously for any collection admitting
disjoint such blocks. For the product inequality in Theorem 1,
use the original independent law. Both sums have mean at least
$64p>6$, and their covariance is the number of common kept tests
times $p(1-p)$.

On a family of $m\le11$ kept tests give each pair mass $p^2$ as
the exact hit set, each singleton mass $p-(m-1)p^2$, and the empty
set the remaining $1-mp+\binom m2p^2$. All masses are nonnegative.
All excluded tests in the original family must miss. The
[eleven-test lemma](joint.md#4-colorings-on-arbitrary-families-of-eleven-tests)
realizes the empty set and singletons. For pairs of equal exponent,
[the earlier isolation proof](pair.md#4-realizing-two-or-three-prescribed-hits)
applies because labels agree in each fiber. The remaining case
is the following lemma.

## 3. Isolating two hits at different exponents

**Lemma.** Any two tests with different exponents of 11 in their
steps can be the only hits in an arbitrary family of at most eleven
tests containing them. No label restriction is needed.

Let $A$ have smaller exponent $r$ and let $B$ be the other target.
The latter lies in one residue class $F$ modulo $11^{r+1}$. Any test
meeting $F$ at least twice lies wholly in $F$, since differences of
indices from 1 through 4 are units. Color $F$ to make $B$ the only
hit among tests inside it, using the singleton lemma. We may flip
all colors in $F$.

If the two targets differ in residue modulo $11^r$, no color is prescribed
in $F$. We detail this case below as
the empty projected class. Normalize by subtracting the first term
of $A$ and dividing by its step, so $A=\{0,1,2,3,4\}$. All rational
coordinates used in enumerations through two points of $A$ have
denominators prime to 11. The same holds for progressions through
two points obtained this way. For such coordinates membership of
actual points in $F$ is either always false in the different-residue
case, or is given by one residue $g$ modulo 11. This follows by
dividing the congruence by $11^r$.

Color $A$ red. If $g\in A$ first flip $F$ as needed to make that
one common point red. Otherwise prescribe one blue in $F$ according
to the table, if the indicated coordinate is an actual point of
$[n]$. No flip condition is needed for the empty projected class.

| $g$ | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Blue coordinate | 5 | 6 | $3/2$ | $5/2$ | $-2$ | $-1$ |

There are at most nine other tests outside $F$. A test with four
red points and one free point forces the latter blue. Let $D$ be
the set of such forced blues, $r_0=|D|$. Each costs at least one
test. Discard tests already containing both colors.

Here are the finite geometry checks. For a test $T$ write $T^*$
for its points outside the projected class. To enumerate tests
through two points $u<v$ choose their indices $0\le i<j\le4$ and
take the points $u+(k-i)(v-u)/(j-i)$ for $0\le k\le4$. We may
include hypothetical rational tests, since only necessary conditions
for actual constraints are used.

1. A previously all-red test or red force outside $F$ must use at
   least three points of $A$. Enumerate through two points of $A$,
   skipping $A$ and tests containing the designated blue. There is
   no empty $T^*\setminus A$. Collect singleton differences into
   a set of possible forces. It has at most three points.
2. For every subset $D$ of the possible forces, collect the union
   $X$ of all two-element $T^*\setminus A$ from tests through two
   points of $A$ avoiding $D$. This includes every free pair on
   which all red must be avoided.
3. Enumerate tests through two points of $D$ avoiding $A$. Every
   $T^*\setminus D$ has size at least two, and every such pair has
   a point outside $X$. This covers all potential all-blue tests
   with at most two free points, since at most one fixed blue can
   come from $F$.

In the empty projected class take $T^*=T$ throughout. These
checks ensure that all remaining one-color prohibitions involve
at least two free points. Moreover no pair forbidden to be all blue
lies inside the union of pairs forbidden to be all red.

### Completing the coloring

Count prohibitions of all red on two and at least three free points
by $z,k$, respectively, and those of all blue by $h,a$. Let $c$
count tests with five free points, which forbid both colors and
are counted separately. Put $r'=\min(2,r_0)$. Then

$$
z+k+h+a+c\le9-r',\qquad h=0\text{ if }r'<2.
$$

For $r'=0$ the $a$ prohibitions have at least four free points,
otherwise at least three. Call this minimum $b$. With independent
red probability $u$, the sum of the probabilities of satisfying
all red prohibitions and of satisfying all blue prohibitions is
at least
$$
(1-u^2)^z(1-u^3)^k(1-u^5)^c+
(1-(1-u)^2)^h(1-(1-u)^b)^a(1-(1-u)^5)^c.
$$
This uses positive correlation for events monotone in the same
direction, proved in the singleton lemma. A sum above one suffices.
Trying $u=i/20$ for $4\le i\le16$ leaves 61 count vectors, all with
$r'>0$.

For those vectors shrink larger one-color prohibitions to triples,
which strengthens them. Replace each unrestricted five-point test
by two separate five-point prohibitions of opposite signs. We even
allow their underlying sets to differ. The following exhaustive
check in `conditioned.py` allows arbitrary intersections subject
only to the pair restriction above.

* Take the side with smaller total edge size, choosing the red
  prohibitions on a tie. Enumerate its ordered sets in increasing
  size. For each new set take any subset of existing vertices and
  fill the remaining slots with fresh consecutive names. This covers
  all systems up to renaming by first appearance.
* To satisfy this side, give the opposite color to a set meeting
  every edge. It suffices to try inclusion-minimal such sets, called
  transversals, coloring the rest the other way. Enumerate them
  by choosing one vertex per edge, taking unions and discarding
  strict supersets. Shrinking a transversal cannot introduce a
  violation of the opposite side.
* Failure would require edges of the other side covering every
  minimal transversal by containment. Pick the first uncovered
  transversal and try every subset of an available edge size as
  a blocking edge. Remove all transversals containing it and recurse
  within the edge counts. Reject a blue prohibition pair contained
  in the union of the red prohibition pairs. If blue was enumerated
  first, recheck all its pairs whenever that red union grows.
  The restriction is preserved by omitting unused edges.

Among 35,263 enumerated systems none admits such a cover. This
proves the lemma and the small-family assertion of Theorem 1.

## 4. Cost of the support

Let $J(t)$ be the largest divisor of $t$ at most 44 prime to 11,
and write $j=J(t), d=t/j$. Before filtering by label, a test occurs
as primary precisely when its residue chain at step $d$ has at least
178 positions. Its span in that chain uses $4j+1\le177$ positions.
If the chain is too short then $n<178d$, so any smaller allowed
divisor $i$ has $n/(t/i)<178i/j<177$ and cannot work either.

For $n\ge178d$ all $n-4t$ starts qualify. For $177d\le n<178d$
the first $n-177d$ chains have length 178 and each supplies $178-4j$
starts. Below this range there are none. Divide by $n$ and integrate
in $s=t/n$ for fixed $j$. The area is

$$
B(j)=\int_0^{j/178}(1-4s)\,ds+
(178-4j)\int_{j/178}^{j/177}(1-177s/j)\,ds
=\frac{j(355-4j)}{2\cdot177\cdot178}.
$$

Now $C$ occurs only for step unit $t/11^r\equiv\pm3\pmod {11}$,
with one projected start per orientation. For fixed $r$ the label
therefore retains one eleventh of starts at these steps up to a
bounded error per step. Indeed the admissible starts are a union of
at most 178 intervals, and the start condition has period $11^{r+1}$
with $11^r$ permitted residues. Put $D$ equal to the least common
multiple of the eligible multipliers. Since $11\nmid D$, the two
unit classes among the ten are independent of $\gcd(t,D)$ in
periodic densities at each fixed $r$, by the Chinese remainder
theorem. The tail $11^R\mid t$ contributes $O(11^{-R})$ uniformly
after division by $n^2$. Thus the overall label factor is $1/55$.
Periodic Riemann sums give the asserted cost
$$
\frac{p}{55D}\sum_{g\mid D}\varphi(D/g) B(J(g)),
$$
evaluated exactly by the verifier. This completes Theorem 1.

## 5. A sharp obstruction on two windows

Take $n=196$ and hosts $[1,185]$, $[12,196]$ of step one.
No test of step divisible by 11 can be primary anywhere, since
that needs a host step divisible by 11. Hence only label $C$ of
the primary tests remains. Direct enumeration gives 64 in each
window and 56 in common. This example also occurs for arbitrarily
large $n=196\cdot11^r$ by multiplying both windows by $11^r$.
On those points the labels are unchanged, and higher exponents
cannot be primary anywhere.

For one set let $K$ be the sum of its 64 pairwise independent
indicators with common hit probability $p$. If $6\le K\le64$ then
$$
0\le \mathbb E[(K-6)(64-K)]=64(1-p)(63p-6).
$$
Section 2 attains the resulting lower bound.

For two sets write $X$ for the number of hits on the 56 common
tests, and $Y,Z$ for the two sums on eight private tests each.
Whenever $X+Y,X+Z\ge6$,
$$
(56-X)(6-X)\le51YZ.
$$
Indeed for $X<6$ put $h=6-X\ge1$. Then $(50+h)h\le51h^2$
and $Y,Z\ge h$. For $X\ge6$ the left side is nonpositive.
In particular the inequality itself is a valid joint counting
constraint whenever the two minima hold, even without independence.
Taking expectations under the prescribed moments gives
$336-3416p+3080p^2\le3264p^2$, which proves the claimed quadratic
lower bound. It fails at $2/21$.

**Equality.** Let $p$ be the positive root and $q=1-p$, so
$23q^2-473q+408=0$. Choose miss counts $(a,b,c)$ in the common and
two private sets from the table. The mass in each row is $u+vq$.

| $(a,b,c)$ | $u$ | $v$ |
| --- | ---: | ---: |
| $(0,2,8)$ | $-99112/1725$ | $109864/1725$ |
| $(0,8,8)$ | $63877/1725$ | $-70804/1725$ |
| $(50,1,8)$ | $-741432/4025$ | $821904/4025$ |
| $(50,5,8)$ | $726952/575$ | $-805744/575$ |
| $(50,8,8)$ | $51008/4025$ | $-55236/4025$ |
| $(51,7,7)$ | $-24640/23$ | $27328/23$ |

Randomly interchange the private counts with probability one half.
Choose uniform miss subsets independently within the three parts
given their sizes. Every row has $a+\max(b,c)\le58$. Substitution
using the quadratic gives
$$
\begin{aligned}
&\mathbb E(1,a,b+c,a(a-1),b(b-1)+c(c-1),a(b+c),bc)\\
&=(1,56q,16q,3080q^2,112q^2,896q^2,64q^2).
\end{aligned}
$$
This gives exactly the desired first and second miss probabilities
and hence the hit probabilities. All masses are positive by checking
the endpoints $0.902155020<q<0.902155021$. The verifier solves these
equations over rational coefficients of $1,q$ and checks every row.
This proves Theorem 2.

## 6. Sharp pair thresholds and three-window obstructions

**Theorem 3.** Keep the support in §2 and require common marginal
$p$ and pairwise independence there. The table gives the smallest
$p$ working for every pair under each rule, with a separate law
allowed for each pair. The host assertions are uniform in $n$.
All statements concern Boolean counts. For brevity $p_h$ denotes
the indicated root in $(0,1/10)$.

| Requirement for two counts | Sharp marginal | Equation |
| --- | --- | --- |
| Six on 185-term hosts, five on hosts of lengths 178 through 184 | $p_{56}=0.097844979\ldots$ | $23p^2+427p-42=0$ |
| Six on all hosts | $p_{60}=0.098991302\ldots$ | $133p^2-195p+18=0$ |
| Six on two arbitrary sets of 64 tests each | $p_{59}=0.099143717\ldots$ | $1036p^2-1888p+177=0$ |

In the last row the sets themselves consist of active indicators,
without reference to hosts. For the first two rows, the rest of the
full vector outside the chosen blocks can always be filled with
independent bits on the support. Different pairs agree globally on
all first and second moments. The small coloring laws of §2 work
throughout since $p<1/10$. The respective costs from §4 are below
$1.15613\cdot10^{-4}$ and $1.16968\cdot10^{-4}$. The first rule
gives only sufficient support for the earlier model on shorter
hosts, which also allows some patterns below five. The lower
obstruction for this row needs only length 185.

### Necessity

With $h$ tests in common and $64-h$ private tests per side, the
argument of §5 gives
$$
(h-X)(6-X)\le(h-5)YZ
$$
for $h\ge6$ whenever both sums are at least six. Take expectations
for $h=56,60,59$, respectively. This gives the three polynomials in
the table. The first must be nonnegative and the last two
nonpositive. Section 5 supplies the
first example. For $h=60$ take $n=366$ and two length-178 hosts of
step 2 starting at 2 and 12. Each has 64 kept tests with 60 shared
by direct enumeration. Secondary tests cannot be kept anywhere at
this $n$. As in §5 the example scales by powers of 11. For arbitrary
sets we can choose $h=59$ directly.

### Sufficient distributions on two sets

Write $t=64-h$. For $1\le h\le63$, row $h$ of `couplings.txt`
lists at most seven possible **hit** counts $(x,y,z)$ in the common
and two private parts. Use $p_{56}$ for $h\le56$, $p_{59}$ for
$h=59$, and $p_{60}$ otherwise. Interchange the two private counts
with probability one half, then sample uniform subsets independently
given the sizes. Solve for the row masses so that
$$
\begin{aligned}
&\mathbb E(1,x,y+z,x(x-1),y(y-1)+z(z-1),x(y+z),yz)\\
&=(1,hp,2tp,h(h-1)p^2,2t(t-1)p^2,2htp^2,t^2p^2).
\end{aligned}
$$
This gives pairwise independence by symmetry. For identical sets
use a single 64-set marginal from the first row. For disjoint sets
use two independent copies. A law can be raised from $p$ to any
larger $p'\le1$ by independently converting each miss into a hit
with probability $(p'-p)/(1-p)$. This preserves pairwise independence
and the minima. In particular all overlaps work at $p_{59}$.

For $h=57,60$ two additional lists in `couplings.py` enforce six
hits on the first set and five on the second at $p_{56}$. Here
omit the random interchange. Use all three individual means,
three second falling factorials and three cross products with
expectations $m_i p$, $m_i(m_i-1)p^2$ and $m_i m_j p^2$ respectively
for group sizes $(m_1,m_2,m_3)=(h,t,t)$.

The verifier reduces squares by the relevant quadratic, solves two
rational systems for coefficients of $1,p$, checks nonnegativity
at both endpoints of a bracketing interval of width $10^{-9}$ and
substitutes back into every equation. It checks all count ranges
and the required minima.

### Which overlaps occur?

In each host take the full set of primary tests of label $C$.
If host steps have different exponents there are no common primary
tests. For unequal steps with equal exponent, the intersection,
if nonempty, is a progression of at most 93 points with step the
least common multiple. Any common primary test is primary in it,
since the least common multiple has that same exponent and the
relative step can only decrease. Its normalized label is fixed
up to the common affine permutation. The maximum multiplicity there
is at most 56. For equal steps an intersection is a consecutive
segment of both hosts and gives exactly the common primaries.

Counting labels as in §2 for every length through 185 gives only
57, 60, 64, 68 and 72 above 56. Trim each full set to 64 by keeping
as many common tests as possible, using the same 64 if available.
This avoids 59, proving sufficiency at $p_{60}$. For the first
row only 57 and 60 need more work. If one host is shorter, use the
asymmetric law with that host second. For two length-185 hosts we
can instead trim the intersection to 56. Indeed if either has
at least 68 primaries of label $C$, the union has at least 72,
so keep 56 common and assign eight other tests exclusively to
each side. Indeed each has at least eight candidates left and
their union has at least sixteen. Remaining common tests may be
assigned to one side only. Otherwise both have exactly 64.
At length 185 a unique normalized label has multiplicity 64.
For equal steps the nonzero shift along the chain must therefore
preserve this label modulo 11, hence be a multiple of 11. The
intersection lies in the first 174 positions of the later host,
where this label occurs at most 56 times. This proves Theorem 3.

### Three actual windows

For $n=207$ take three length-185 windows starting at 1, 12, 23.
Each has 64 kept tests. Adjacent pairs share 56 and the triple
intersection has 49. At $p_{56}$ the §5 inequality is tight almost
surely for each adjacent pair. Thus each adjacent intersection
count is 5, 6 or 56, by the equality cases in its proof. If the
first is 56 then the second is at least 49 and therefore also 56.
The middle count $M$ is then at least $56+56-49=63$.

Writing $X$ for the first intersection count gives
$$
\Pr(X=56)=\frac{\mathbb E[(X-5)(X-6)]}{51\cdot50}
=\frac{3080p^2-560p+30}{2550}.
$$
But $57^2\Pr(X=56)>\mathbb E[(M-6)^2]=4032p^2-704p+36$ at
$p=p_{56}$, a contradiction. Thus even the first sharp pair
threshold fails for three windows with the actual length-185 rule.

For a quantitative version denote the common count on all three by
$k$, the two adjacent-only counts by $b,c$, the middle-only count by
$e$, and the outer-only counts by $a,d$. Write $X=k+b$, $Y=k+c$,
$M=k+b+c+e$ and set
$$
U=51a(c+e)-(56-X)(6-X),\qquad V=51d(b+e)-(56-Y)(6-Y).
$$
A finite inequality with $f(x)=(x-5)(x-6)$ is
$$
1083(f(X)+f(Y))\le1700(M-6)^2+1875(U+V).
$$
Enumerate $0\le k\le49$, $0\le b,c\le7$, $0\le e\le1$ with
$M\ge6$. It suffices to check $a=(6-X)_+$, $d=(6-Y)_+$, since
increasing either only increases the right side. Taking expectations
gives $2568p^2+37724p-3717\ge0$, hence $p>0.097879$.

There is also a quantitative failure for the stronger six-hit
requirement on shorter hosts. At $n=378$ use three length-178
hosts of step 2 starting at 2, 12, 24. The kept sets have a common
core of 56 and four disjoint groups of four outside it. Their hit
counts are $K+A+B,K+B+C,K+C+D$, with $K$ on the core.
Put
$$
\begin{aligned}
U&=55AC-(60-K-B)(6-K-B),\\
V&=55BD-(60-K-C)(6-K-C),\\
Q&=2AD-2AB-2CD+AC+BD.
\end{aligned}
$$
Enumeration over $0\le K\le56$, $0\le A,B,C,D\le4$ with the
three minima gives $6(U+V)+25(Q-(B-C)^2)\ge0$. Since
$\mathbb E Q=0$ and $\mathbb E[(B-C)^2]=8p(1-p)$, expectation
requires $793p^2-1165p+108\le0$, hence $p>0.099433$.
This exceeds even the arbitrary-pair threshold. We claim no sharp
three-window value. Neither obstruction excludes different supports
or correlated pairs.

## 7. A separate obstruction to matching triples

There is a reason to distinguish second moments from the previous
degree-three requirement. Write tests as (start, step) and take
$n\ge1958$. Consider
$$
A=(241,3),\quad A'=(241,14),\quad B=(118,33),\quad B'=(151,33).
$$
All four occur in the 185-term host starting at 118 of step one.
The first three are kept. For $B$ use a 178-term host of step 11
starting at 8. The last has a different label and is excluded.
If the first three hit, the intersections at 241 and 250 force
one color throughout their union. It includes $B'$ since the new
last point 283 belongs to $A'$. Thus the four-test coloring rule
requires $L_3(H_A H_{A'}H_B)\le L(H_{B'})=0$ for any extension
$L_3$ of the table to degree three.

In the block law of §2 on this host the secondary bit $H_B$ is
independent of the joint vector $(H_A,H_{A'})$. Its triple probability is $p^3>0$.
This rules out **every** lift of these moments that keeps this
independence and asks for agreement on triples with the four-test
rule. It does not exclude other couplings. These results leave open
the order of $\delta_k$ as $k$ grows.

## 8. Reproduction

From the repository root with Python 3.10 or later run

```sh
python3 -B problems/1186/code/joint.py
python3 -B problems/1186/code/pair.py
python3 -B problems/1186/code/conditioned.py
python3 -B problems/1186/code/threshold.py
python3 -B problems/1186/code/couplings.py
```

The first two include the checks for the earlier isolation lemmas.
The last three use only the standard library and exact arithmetic.
No numerical optimizer is required to verify the result.
