# Few nearly monochromatic progressions with an explicit length threshold

David Rosa · Erdős problem 1186 · 23 December 2026

## 1. Statement

Use natural logarithms and let $k$ be an integer with $L=\log k\ge48$. Put

$$
S=\sqrt{k}\,L^{7/2},\qquad
96S/k\le p\le1/8,\qquad
B=1/2-2/L-1/L^2,\qquad
b=B\log\frac1{p+p^2}-\frac p2\log\frac1p.
$$

Call a $k$-term progression **bad** if at most $pk/4$ of its terms differ
from some one color. Count positions with multiplicity. There are two
conclusions, with possibly different colorings.

1. A periodic two-coloring of the integers has limiting fraction of bad
   progressions in $[n]$ at most $5e^{-bk}$ as $n\to\infty$.
   In particular $2(k-1)\limsup_n A(n;k)/n^2\le5e^{-bk}$ in the
   [notation of the original proof](bound.md).
2. For some integer $M>2^{-D}e^{bk/2}/4$, where
   $D=\lfloor\sqrt{k}/(8L^{5/2})\rfloor$, a two-coloring of
   $\mathbb Z/M\mathbb Z$ has **no** bad progression of nonzero step.
   Thus for every integer $r\ge2$,
   $W_r(k)>M^{\lfloor\log_2 r\rfloor}$. Even allowing $pk/4$ exceptions
   to one color on a progression does not force one at this length.

At $p=96S/k$ this permits $24\sqrt{k}\,L^{7/2}$ exceptions and gives

$$
b=\tfrac14 L-\tfrac74\log L-1-\tfrac12\log 96+o(1).
$$

For example, the resulting two-color van der Waerden lower bound has
logarithm at least $kL/8-(7/8)k\log L-O(k)$. Taking $p=k^{-a}$ with
fixed $0<a<1/2$ and sufficiently large $k$ depending on $a$ allows $k^{1-a}/4$ exceptions at
$b=(a/2+o(1))L$. These statements leave the order of $\delta_k$ open.

We use the construction of [the earlier note](bound.md), based on
[OpenAI, §§2–6](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf).
Here we separate the error in the outer colors from the loss in key
collisions, bound the small-prime multiplier more tightly, and use
two lower-tail estimates in place of exact monochromaticity. All
size estimates needed from the earlier argument are given below.

## 2. Scales and word counts

Set $H=\lceil12DL^3\rceil$ and let $q$ be any prime satisfying

$$
 k/(4D)\le\log q\le 2.1 S.
$$

Use $N=q^D$ and
$\lambda=\prod_{\ell\le H\text{ prime}}\ell^{\lfloor L/\log\ell\rfloor}$.
We will use the estimates

$$
.99\sqrt{k}/(8L^{5/2})\le D,\qquad
H\le13DL^3<k,\qquad L k^{1/3}\le H,\qquad
\log N\le kL,\qquad q>k.
$$

Indeed $e^{L/2}/(8L^{5/2})>10^5$ at 48 and increases, and
$H\ge(12\cdot.99/8)\sqrt{kL}$. These and the bound
$96L^{7/2}e^{-L/2}<1/8$ follow by monotonicity on $L\ge48$.
Also $B>.45$ and $.6<b<L/4$ since $p\log(1/p)$ increases up to $1/8$
on our range and $\log(64/9)>1.9$.

We have $\log\lambda\le7H$. In fact $\sum_{\ell\le H}\log\ell\le3H$
over primes by bounding the product in each $(m,2m]$ by
$\binom{2m}{m}\le4^m$ for dyadic $m$ and rounding $H$ up to a power of
two. Each prime above $k^{1/3}$ contributes at most twice its logarithm.
The remaining primes contribute at most $k^{1/3}L$ in total.

Use the coordinates $x_i(n)=n/q^i$, $y_i(n)=\lambda x_i(n)$ modulo
one, the grid of width $w=k^{-5}/\lambda$ for $x$, and the $k^3$
coarse intervals with the adaptive fine cuts for $y$ in
[§1](bound.md#1-coordinates-and-labels). Each $y$ coordinate uses
at most $k^{10}$ fine intervals. Indeed each half takes at most
$1+2k^4\log(1+N)$ intervals by the stated geometric construction.
A label records all $x$ and fine $y$ intervals. A word lists the
labels along a progression in $\mathbb Z/N\mathbb Z$ of nonzero step.

For $s$ affine comparisons on $d$ parameters, at most $(4s)^d$
joint sign patterns occur for $s\ge1$, including equality. Adding a
hyperplane increases the face count by at most twice the face count
on the new hyperplane. This gives $\sum_{i=0}^d 2^i\binom{s}{i}$
as an upper bound, which suffices. For a partition with $F$ intervals
on one circle at most $2k^2 F$ comparisons suffice, testing the $k$
unreduced affine terms against endpoint translates. This gives two word counts.

* The log of the total word count is at most
  $2D\log\lambda+40DL\le 4k/L^2$.
  Indeed the two arrangements use at most $2k^7\lambda$ and
  $2k^{12}$ comparisons per coordinate, and
  $14DH+40DL\le (182+40/L^2)k/(64 L^2)$.
* The log of the number of repeated-label words containing a fixed
  label is at most $40DL$. For a repeat at gap $h$ write
  $x(d)=(t+u)/h$ modulo one with $t$ integral modulo $h$ and
  $\|u\|_\infty\le w$. Fix $h,t$ and the index of the given label
  in at most $k^{D+2}$ ways. In each $x$ coordinate each term then
  ranges over width at most $(2k+1)w$ in the two scalar parameters
  of [§2](bound.md#2-words-and-returns), so $4k^2$ comparisons
  suffice per coordinate for the whole word. Use the same free
  $y$ count as above. The log bound follows from
  $(D+2)L+2D\log(16k^2)+2D\log(8k^{12})\le40DL$.

## 3. Outer colors and band collisions

We recall the geometric dichotomy in [§2](bound.md#2-words-and-returns).
For a repeated label the rational vector $\lambda t/h$ has order
one or greater than $H$, by the prime powers in $\lambda$. In the
first case the step in each $y$ coordinate has a lift of size at most
$k^{-5}$. If the lifted segment between the first and last samples meets a coarse endpoint with
nonzero slope $v$, every term is within $k|v|$ of a coarse endpoint.
Since $|v|\ge1/N$, the adaptive intervals there have width at most
$k^{-4}(k+1)|v|<|v|$, contradicting the repeat
since $k|v|<1/2$ and different indices are at least $|v|$ apart
on the circle. Thus all terms lie
in one coarse box. In the other case different residues of the index
modulo the order are in different boxes, by separation
$1/h-k^{-4}>k^{-3}$ in some coordinate. Each box then occurs at
most $2k/H$ times.

A confined progression with a repeated label is exceptional. All
others are ordinary. Independently color labels by fair bits. As
in [§3](bound.md#3-outer-colors), the weighted Hoeffding bound for
either bit occurring fewer than $(1/2-2/L)k$ times in an ordinary
word is at most $2e^{-8k/L^2}$ without repeats and $2e^{-4H/L^2}$
with repeats. Test each word once. Twice these probability bounds
sum over neighbors of any event to at most

$$
4e^{-4k/L^2}+4k\exp(40DL-4H/L^2) < 1/2
$$

since $H\ge12DL^3$. The local lemma gives outer colors meeting
the count on every ordinary word.

Use the key consisting of the label and the integer part of
$\|qy-Z_C\|_2^2$, with one independent uniform $Z_C\in[0,q]^D$
per coarse box $C$. Since $q>k>H$, we have $q\nmid\lambda$ and every
nonzero step has order at least $q$. All $k$ inputs are distinct.
Distinct scaled points are separated by at least
one in some coordinate, by taking the first nonzero base-$q$ digit
of their input difference multiplied by $\lambda$. As in
[§4](bound.md#4-separating-the-perturbation-variables), each pair
in a box collides with probability at most $1/q$ by conditioning
on all but that coordinate of the center.

On an ordinary progression with repeated labels more than $k/L^2$
positions in nonsingleton keys would require at least $H/(2L^2)$
colliding boxes. The probability of any violation is at most

$$
N^2 2^k(k^2/q)^{H/(2L^2)}<1.
$$

Indeed $\log q\ge4L$, $H/(2L^2)\ge6DL$ and
$D\log q\ge k/4$, so the log is at most
$(2-3L)D\log q+k\log2<0$. Fix successful centers. Each color
then occurs on at least $Bk$ distinct keys on each ordinary
progression, discarding all nonsingleton positions.

## 4. Two tails

Flip independently with probability $p$ per key. On a confined
progression the representatives of $y$ are affine since the box
has side less than $1/3$. The scaled points are collinear with
spacing at least one, so each key occurs at most twice by splitting
the line at the projection of the center and comparing squared
distances on each half.

Test each distinct exceptional key word against each target bit.
Let $X$ count positions disagreeing with that bit. A key of
multiplicity $m\in\{1,2\}$ disagrees with probability at least $p$.
Using $1-e^{-m/2}\ge m(1-e^{-1})/2$ and independence,

$$
\Pr(X\le pk/4)\le e^{pk/8}\mathbb E e^{-X/2}
\le\exp\{pk(1/8-(1-e^{-1})/2)\}\le e^{-pk/6}.
$$

For a fixed confined label word the band indices are floors of
one quadratic polynomial evaluated at $0,\ldots,k-1$. There are
at most $k(Dq^2+1)$ planes testing against integer thresholds in
$[0,Dq^2]$. Thus the log of the number of such band words is at most
$3\log(4k(Dq^2+1))\le6\log q+9L$.

By the anchored count in §2 the sum of twice the exceptional event
bounds over events meeting any list of $k$ keys is at most

$$
4k\exp(40DL+6\log q+9L-pk/6)<1/2.
$$

Indeed $40DL+9L+\log(8k)<S$, $6\log q\le12.6S$ and $pk/6\ge16S$.
Condition on avoiding all exceptional bad events. The local lemma
and the conditional argument of [§5](bound.md#5-flipping-and-counting-survivors)
show this is possible and multiply probabilities of events on
at most $k$ keys by at most two.

For an ordinary progression and a target bit, use one representative
of each distinct key initially disagreeing with the target. There
are at least $Bk$ representatives. Before conditioning each still
disagrees with probability $1-p$, independently. Since $X$ counts
at least these disagreements, we obtain

$$
\Pr(X\le pk/4)\le p^{-pk/2}\mathbb E[p^{2X}]
\le p^{-pk/2}(p+p^2)^{Bk}=e^{-bk}.
$$

Accounting for conditioning and two targets gives $4e^{-bk}$
for every ordinary progression.

## 5. Choosing the period

For the first conclusion take a prime between $k^{k/(4D)}$ and
twice this quantity by Bertrand's postulate. This meets §2 since
$kL/(4D)+\log 2\le (2/.99)S+\log 2<2.1 S$.
Averaging over the conditional distribution, some coloring has bad
fraction over all pairs of group residues at most
$1/N+4e^{-bk}\le5e^{-bk}$, including zero steps. Repeat it
periodically. For each fixed residue pair there are
$n^2/(2(k-1)N^2)+O_{k,N}(n)$ admissible interval progressions
by summing over positive steps in the given class. This proves
the limiting assertion.

For the second conclusion put $T=(e^{bk/2}/4)^{1/D}$ and take
a prime $T/2<q<T$ by Bertrand's postulate. We have
$\log(T/2)>k/(4D)$ since $b>.6$ and $.05k>\log4+D\log2$.
The upper bound follows from $b<L/4$ as above. Now $M=q^D$
has the required size, with $4M^2e^{-bk}<1$. A union bound gives
a cyclic coloring with no bad nonzero step.

Finally take $u=\lfloor\log_2 r\rfloor$ and color the integers
$0,\ldots,M^u-1$ by the tuple of cyclic colors of their $u$ base-$M$
digits. For positive step $d<M^u$, let $i$ be maximal with
$M^i\mid d$. The digit of place value $M^i$ follows a progression
of nonzero step $d/M^i$ modulo $M$, since the lower digits are
constant. Disagreement in that digit color implies disagreement
of tuples. Translating the interval by one proves the claim.

## 6. What the estimates cannot give

There is a quantitative obstruction to improving the second term
by tuning the balance tolerance alone. For $0<\eta<1/2$ and $0<p<1$, consider parameter
choices satisfying the following inequalities with fixed implicit
constants.

$$
 DH\ll\eta^2 k,\qquad DL\ll\eta^2 H,\qquad
 kL\ll D\log q,\qquad \log q\ll pk.
$$

These model the global and anchored word budgets with outer tolerance
$\eta$, a period of logarithmic size at least a constant times $kL$,
and the exceptional-event budget. They imply
$D\ll\eta^2\sqrt{k/L}$ and $p\gg L^{3/2}/(\eta^2\sqrt k)$.
Thus even the optimistic exponent $(1/2-\eta)\log(1/p)$ is at most

$$
\tfrac14L-\tfrac74\log L+O(1).
$$

Indeed putting $z=\eta L$ gives
$\log(1/p)\le A+2\log z$ with
$A=L/2-(7/2)\log L+O(1)$. For $z\le1$ the result follows at once.
For $z>1$ the excess over $A/2$ is at most
$\log z-z/4$ for large $L$, since $A\ge L/4$.
Our choices attain this order of the second term when $p=96S/k$
and $\log N\asymp kL$. This is a limit of those four inequalities.
A different count, a smaller required period or a different way of
handling the exceptional words could evade it.

## 7. Lower bounds from actual words

Under the period assumption in §6 the exponent ceiling follows even
from sums of exact probabilities, after merging identical events.
Keep the same grids, multiplier, keys, independent fair outer bits
and independent flips, but allow integers $2\le H<k$, $D\ge2$,
prime $q>k$, $kL\ll\log N$, $0<\eta\le1/4$ and $0<p\le1/2$,
varying with $k$. The period condition is automatic if one wants
limiting bad fraction $\le e^{-c kL}$ for fixed $c>0$ from a period
$N$, since steps divisible by $N$ contribute $1/N$.

Use the following two families of events.

* For each ordinary label word, a bit occurs fewer than
  $(1/2-\eta)k$ times.
* After fixing centers and outer colors, for each exceptional key
  word, exact monochromaticity under the unconditioned flips.

A variable is essential if changing it alone can change the indicator.
Suppose no event is certain. We allow either of the following
hypotheses for each family, uniformly in $k$ and the variable.

1. For each variable the probabilities of the **distinct events** for
   which it is essential have bounded sum. Identify identical events
   as subsets of the underlying product space.
2. For each variable the **union** of all events for which it is
   essential has probability at most $1-\delta$, with a fixed
   $\delta>0$.

**Claim.** Then $(1/2-\eta)\log(1/p)\le L/4-(7/4)\log L+O(1)$.
The first hypothesis holds for the usual asymmetric local lemma
criterion on the graph joining events that share essential variables.
Indeed events needing a fixed variable form a clique. If the criterion
uses weights $x_i\in[0,1)$, the sum of probabilities on a clique $C$
is bounded by $\sum_{i\in C}x_i\prod_{j\in C\setminus\{i\}}(1-x_j)
\le1$ by considering exactly one success in independent trials.
The second hypothesis allows arbitrary grouping into unions if each
group is charged to every variable essential to a member and the
sum of group probabilities at a variable is at most $1-\delta$.
It also covers charging larger events in place of individual failures
under that same budget. We make no claim for charges that omit
variables after grouping or for other dependency arguments.

We use ordinary words whose failures share an essential label but
are otherwise on disjoint variables. Their failures are distinct
and mutually independent. Indeed each nonconstant indicator is
invariant under complementing all its bits, so it needs at least
two variables. Its conditional probability given the common bit
is independent of the value of that bit. Conditional independence
therefore gives independence. Under either hypothesis their summed
failure probabilities are bounded, since the probability of avoiding
all is at most the exponential of minus that sum.

**A probability lower bound.** For any word with $s$ distinct labels,
where $s$ tends to infinity, the first failure probability is at least
$\exp(-O(\eta^2 s+\log s))$. Indeed take
$m=\lfloor(1/2+\eta)s\rfloor+2$ and $u=m/s<1$.
Exactly $m$ one-bits among the labels has probability at least

$$
\frac{\exp(-s[u\log(2u)+(1-u)\log(2-2u)])}{s+1}.
$$

The binomial mass at its mode $m$ for bias $u$ is at least $1/(s+1)$.
Changing the bias to $1/2$ gives the formula, and $\log x\le x-1$
bounds the bracket by $4(u-1/2)^2$. Given this event the expected
fraction of one-bits among positions is $u\ge1/2+\eta+1/s$, whatever
the label multiplicities. Since that fraction is at most one, the
chance it exceeds $1/2+\eta$ is at least $1/s$.

**Forcing a fine enough digit grid.** Fix the start at zero and the
least significant base-$q$ digit of $d$ at $\lfloor q/k\rfloor$.
The first coordinate step is in $[1/(2k),1/k]$, giving $k$ distinct
labels, with first coordinate distinguishing the index even between
different words. Two such words can meet away from zero only at the
same positive index $j$. For any fixed word and this $j$, the fraction
of possible steps giving the same label there is at most
$(w+1/q)^{D-1}$. Indeed multiplication by $j$ permutes the lifts
of the fixed low digit onto the lifts of its product modulo $q$.
Revealing the higher digits of $jd$ successively gives a translated
grid of mesh $1/q$ in each new coordinate. An interval contains at
most $qw+1$ points. Greedily choosing a step and removing all
intersections outside zero therefore retains at least

$$
k^{-1}(\min(q,k^5\lambda)/2)^{D-1}
$$

words. Each event needs the start label by symmetry in the $k$ labels
and nonconstancy. Applying the summed probability bound and the tail
bound with $s=k$ gives

$$
D\min(\log q,5L+\log\lambda)\ll\eta^2 k+L.
$$

Since $D\log q\gg kL$, for all large $k$ it follows that
$5L+\log\lambda\ll(\log q)/L$. In particular $q\ge\lambda^2 k^{40}$.
Also $\log\lambda\gg H$ since $\lambda$ contains the least common
multiple through $H$. Indeed $\binom{H}{\lfloor H/2\rfloor}$ divides
that multiple by the factorial valuation formula (each prime power
contributes a floor difference of zero or one), and it is at least
$2^H/(H+1)$. Thus $DH\ll\eta^2 k+L$.

**A common interior start.** For any integer $1\le h<k$ there is a
scalar $z$ such that all $z+j/h$ modulo one stay at distance at least
$R=1/(10\lambda k^{12})$ from every $x$ cut and every pullback of a
fine $y$ cut under multiplication by $\lambda$. First exclude points where some
$\lambda(z+j/h)$ lies within $2k^{-6}$ of a coarse boundary,
costing length at most $4hk^{-3}$. Now only fine cuts at distance
at least $k^{-6}$ from a coarse boundary matter since $\lambda R<k^{-6}$.
There are $O(k^4 L)$ such cuts per half, independently of $N$, since
successive positive cut distances grow by a factor at least
$1+k^{-4}$ until truncation. Thus the remaining exclusions have
total length $O(Rh\lambda(k^5+k^7 L))=o(1)$.
Choose a start $a$ with every
$x_i(a)$ within $1/q$ of $z$ in circle distance. This is possible
by successive digit choices as above. The start can depend on $h$.

**Exceptional words.** Use $h=1$ and steps $d=m q^{D-1}$ for
$1\le m\le qR/(4k)$. All labels are the start label, since only
the last coordinate moves and it moves by less than $R/2$ in total.
All words contain the same initial key for any fixed centers. The
scaled $y$ step has last coordinate $\lambda m$ and all others zero,
with no wrap. Hence the second difference of the first three squared
distances is $2\lambda^2m^2$. Taking floors changes it by less than
two in absolute value, so different $m$ give distinct key words.
There are at least $\sqrt q$ choices for large $k$ by the grid
bound above. All outer bits agree. Exact monochromaticity depends
on every key, since there are at least $k/2$ keys.

For each fixed positive index $j$ any given key occurs for at most
two values of $m$. The scaled last coordinate has spacing
$j\lambda\ge1$ as $m$ varies, and the same two-half-line argument
as in §4 applies. Discard at most $2k$ choices that revisit the
initial key. Greedily select words with otherwise disjoint keys,
losing at most $2k^2$ choices per selection. This gives
$J\ge(\sqrt q-2k)/(2k^2)$ distinct events needing the initial key.
The probability of no flips is at least $(1-p)^k\ge e^{-2pk}$, so the
first hypothesis gives $J e^{-2pk}=O(1)$.

For the union hypothesis we may assume $p\le\delta/2$, since for
larger $p$ the claimed exponent bound is immediate. Conditional
on no flip at the initial key, the events are independent with
probability at least $e^{-2pk}$ each. The probability of avoiding
all is thus at most $p+\exp(-J e^{-2pk})$. As this is at least
$\delta$, we again have $J e^{-2pk}=O(1)$. Since $\log q/L\to\infty$
by the digit grid estimate, we obtain
$\log q\ll pk$, whence $D\gg L/p\gg L$.

**Rotating words.** We now have $H=o(k)$ from the bound on $DH$.
Take a prime $h$ between $U=\max(H,\lceil k^{1/3}\rceil)$ and $2U$.
Consider a pattern with one distinct label per index residue modulo
$h$. The failure event on these $h$ bits is invariant under complement
and is nonconstant when realized as an ordinary word, by hypothesis.
We will realize the pattern for any choice of anchor residue $r$.
Choose $r$ to be an essential residue. Such a choice exists since
the indicator as a function of the $h$ residue bits is independent
of their label names.

Use the common interior point $a$ at index $r$. For each nonzero
$t\in(\mathbb Z/h\mathbb Z)^D$ choose $d$ with $x_i(d)$ within
$1/q$ of $t_i/h$ in each coordinate and use start $a-rd$.
Every term at index $i$ is within $k/q<R$ in each $x$ coordinate
of the ideal point $(z,\ldots,z)+(i-r)t/h$. Thus the labels repeat
with period $h$. Two different residues give different labels by
separation $1/h$ in some ideal coordinate. They also give different
coarse boxes since $h>H$ is prime, $h\nmid\lambda$, and the ideal
orbit avoids all cuts. This proves the promised realizability
without any assumption on $r$. Keep one nonzero vector per line
through zero over the field of order $h$. Outside the common residue
the ideal points for different lines have distance at least $1/h$
in some coordinate, so these words share only the essential anchor
label. The summed probability bound for $(h^D-1)/(h-1)$ words with
$s=h$ implies $DL\ll\eta^2 U+L$, hence $DL\ll\eta^2 U$.

If $U=H$ these inequalities force the four costs in §6, absorbing
the additive $L$ in the global estimate since $D\gg L$ and
$H\ge k^{1/3}$. Otherwise $D\ll k^{1/3}/L$ so
$p\gg L^2/k^{1/3}$, giving an even smaller leading coefficient.
This completes the proof.

## Reproduction

Run `python3 problems/1186/code/robust.py` from the repository root.
It checks scalar comparisons at the cutoff, exact probabilities for
small weighted words, the digit argument and both kinds of anchored
returns. It imports the dyadic shell variant from [check.py](../code/check.py).
Two negative controls drop the multiplicity or independence assumption.
The exponent table uses decimal approximations. The mathematical
proof does not rely on these experiments.
