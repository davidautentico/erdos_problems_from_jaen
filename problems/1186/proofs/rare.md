# A unique monochromatic five-term progression in 178 terms

David Rosa · Partial result on Erdős #1186 · 22 December 2026

A test is a five-term arithmetic progression in $[n]$, specified by
its first term $a$ and positive step $d$. A hit is a monochromatic
test in a two-coloring. Write $A(n;5)$ for the minimum number of hits
and $\delta_5=\liminf_{n\to\infty} A(n;5)/n^2$.

**Results.** Of the 3,872 tests in $[178]$, exactly twelve can be
the only hit. All are within one position of an end in the sense that
$a\le2$ or $a+4d\ge177$. Moreover

$$
A(m;5)=\begin{cases}
m-177 & 177\le m\le181,\\
4 & m=182,\\
5 & m\in\{183,184\},
\end{cases}
\qquad
\boxed{\delta_5>3.065\cdot10^{-5}}.
$$

The finite equalities hold even when counting only steps at most 44.
The proof is computer-assisted. It recovers the classical forcing
length 178 independently. The interval inequality uses more than the
list of possible singletons. Section 4 proves an upper limit of
$2.22\cdot10^{-5}$ for a linear method using that list alone,
and $4.54\cdot10^{-5}$ with the minima through 181. Section 5
uses extensions to reach length 184 and gives a corresponding ceiling
of $5.73\cdot10^{-5}$. These limits apply only to the methods. The value of $\delta_5$
and the asymptotic order for growing progression lengths remain open.

## 1. Singletons

Here are all possibilities, giving the number of labelled colorings
**per position**, with colors distinguished. The reflected start
is $179-4d-a$.

| Start | Step | Reflected start | Count at each start |
| ---: | ---: | ---: | ---: |
| 1 | 7 | 150 | 12,210 |
| 2 | 15 | 117 | 5,516 |
| 2 | 27 | 69 | 796 |
| 1 | 29 | 62 | 2,450 |
| 2 | 37 | 29 | 4,400 |
| 1 | 44 | 2 | 193,624 |

In total 437,992 colorings have exactly one hit. For every one,
extending either end in either color adds at least one hit. For example, a test
of step 7 starting at 1 can be the sole hit, but one starting at 3
cannot. The file `code/rare-178.txt` gives one witness for each of the
twelve positions. This list of positions on its own does not imply
the extension check. Two successive 178-term windows could share
the same step-44 test at relative starts 2 and 1.

## 2. Exhaustion and extensions

Run the following search twice, with $(m,H)=(178,1),(180,3)$.
We seek every word with at most $H$ hits up to the reductions below.
At these two lengths all possible steps are at most 44. Split the word into its odd and
even positions. Hits internal to the two classes are disjoint, so
some class has at most $\lfloor H/2\rfloor$ hits. Reversal exchanges
the classes since $m$ is even. Take the odd positions as this
class and complement if needed to set the color at $m-1$ to zero.

**First class.** Read these positions in descending order. Try all
14-bit prefixes with leading zero, counting hits directly. At each
later digit try both colors, charging one for each newly completed
hit. If $k$ digits have been read, the new cost of color $c$ is the
number of $1\le h\le\lfloor k/4\rfloor$ for which the four previous
digits at distances $h,2h,3h,4h$ are all $c$. Drop branches over
the class budget. This counts every internal hit at its last digit.

The implementation stores the newest digit at bit zero. For
$h\le16$ it gathers bit $jh-1$ into bit $h-1$ of mask $j$ for
$j=1,2,3,4$. The lookup is a union of bit selections, checked on
each basis vector at startup. Intersect the four masks or their
complements and retain just the valid distances. Larger distances
are tested individually. The budget here is at most one, so only
the distinction between zero, one and several set bits matters.

**Second class.** For a surviving first class with $q$ hits, take
budget $H-q$. Visit even positions from the center out, alternating
right and left after the first position. Assign every test meeting
this class to its last visited member. For each of its two possible
monochromatic colors keep the test if all first-class members have
that color, including both options if there are no such members.
At a visit charge each retained test of the chosen color whose
earlier second-class members also have that color. Recurse for
both choices within budget. Each hit is charged exactly once. Costs
are nonnegative so neither recursion can lose a feasible word.

The exhaustive output gives the counts below. The third column
counts first classes and the fourth counts completed words in the
chosen orientation and color normalization.

| $m$ | $q$ | First classes | Completions |
| ---: | ---: | ---: | ---: |
| 178 | 0 | 66,554 | 122,184 |
| 180 | 0 | 55,944 | 46,950 |
| 180 | 1 | 522,304 | 299,636 |

The program checks each completion by a fresh scan of all tests.
Every completion uses the whole budget. To recover the table in §1,
for odd $d$ the unique hit meets both classes so both classes are
free internally. Only doubling for color exchange is necessary.
For even $d$ only one class is free internally. Include the reversal
as well as both color choices. We need no orbit sizes at 180.

**Extensions.** At the right end mark as forbidden any color seen at
all four positions $m+1-jd$ for $1\le j\le4$, for some $1\le d\le44$.
At the left end use $jd$. Both colors are forbidden at each end
of every completion. This condition is invariant under reversal
and color exchange. Any length-$(m+1)$ word with at most $H$ hits
of steps at most 44 would have a prefix in the search up to those
symmetries. That prefix already has $H$ hits and the last position
adds at least one, a contradiction.

For matching upper bounds use the prefixes of this word (join lines).

```text
011011110111100010111010010000100001110100010110111101101000
101110000100001001011101000101101111011010001011101001000010
0001110100011110111101111000101110000100001001011101000111101
```

Its only hits are $(2,44),(3,44),(4,44),(5,44)$, even including
step 45. They end at positions 178 through 181 respectively.

## 3. From finite words to an interval

Use the start selection and weights of [the endpoint argument](endpoints.md),
with a longer host. A host is an $m$-term AP in $[n]$ of step $t$.
Use only tests inside it of step $jt$, $1\le j\le44$. Each host
contains at least $m-177$ such hits for $178\le m\le181$. The
restriction matters at 181 because $j=45$ would introduce additional
capacity constraints.

Set $a=m-4$. In each residue chain of step $t$ use hosts starting
at ranks $1,1+a,1+2a,\ldots$ that fit. Two chosen hosts of this
step share at most four points. The number selected is $nB_m(t/n)$,
where

$$
B_m(s)=\sum_{r\ge1}\min\{s,(1-(ar+3)s)_+\}.
$$

Indeed the $r$-th starts run from $1+(r-1)at$ to $rat$, clipped at
$n-(m-1)t$. This bounded function vanishes above $1/(m-1)$.

Write $t=bu$ uniquely with $b$ free of primes at most 44 and $u$
composed of those primes. The allowable $b$ have periodic density
$P=\prod_{p\le44\text{ prime}}(1-1/p)$. Each row of
`code/endpoints/packing.txt` gives $x,y$ and pairs of indices $u$
and integer weights in units of $10^{-7}$. For $x\le n/b<y$ use
the row's weights $w_u$, zero where unspecified or outside the
ranges. For every $v$ the sum of $w_u$ over $ju=v$ with
$1\le j\le44$ is checked to be at most one. Since $j$ has only
small prime factors this checks every conflict for a test of step
$bv$. Hence the weighted hit count is at most the total hit count.

Riemann sums over the allowed $b$ give

$$
\delta_5\ge(m-177)P\sum_{\rm rows}\sum_u w_u
  \int_{1/y}^{1/x} B_m(us)\,ds.
$$

The certified right sides exceed $6.50,12.85,19.05,25.10$ in units
of $10^{-6}$ for the four successive lengths. To integrate from
$1/x$ to infinity put $k=\max(0,\lfloor(x/u-4)/a\rfloor)$ and
$z=(a(k+1)+3)u$. Summing the triangles cut by this lower endpoint gives

$$
\frac1u\sum_{r=1}^k\frac1{2(ar+3)(ar+4)}
 -\frac{ku}{2x^2}+\frac{(x-z)_+^2}{2zx^2}.
$$

The last term is the sole possible partially included descending
side after the first $k$ triangles. Round each summand in the sum
down to a multiple of $10^{-24}$ and add $k$ such units for an
upper estimate. Subtract the upper estimate at $x$ from the lower
one at $y$.

## 4. What information is missing from the list?

Consider a variable for each test in $[n]$ indicating a hit. In the
first model, each length-178 host allows any of the twelve singleton
patterns or **any** Boolean pattern of weight at least two. In the
second, also impose the local lower bounds $m-177$ on hosts of lengths
179 through 181 using relative steps at most 44. Shorter lengths
through 177 have minimum zero. Use arbitrary linear inequalities
valid on each individual host under its stated rule, combine with
nonnegative multipliers and require the resulting coefficient of
each test to be at most one. Signed coefficients within inequalities
are permitted. This model does not require the patterns on different
hosts to arise from one coloring.

Here are ceilings on the resulting lower bounds divided by $n^2$
in the limit superior. It suffices to assign numbers in $[0,1]$
to all tests, lying in the convex hull of each host's allowed
patterns. Indeed all inequalities then hold, so the certified
bound cannot exceed the sum of these numbers. The cube cut by
$\sum_i z_i\ge h$ for integral $h$ is the convex hull of its
Boolean points. Two fractional coordinates could be perturbed
oppositely at a vertex, and one fractional coordinate would leave
the sum constraint slack.

Take $h=2$ for the first model and $h=4$ for the second. It suffices
to give every 178-term host sum at least $h$. Each longer host
contains its first 178 terms and all the corresponding tests of
relative step at most 44.

**Prices.** Use the rows of `code/endpoints/cover.txt` with the
same units and indexing convention, now with $y=0$ denoting infinity.
At step $t=bu$ let $a_t,c_t$ be the prices at indices $-u,u$
respectively, default zero. Set $a_t=1$ for $u>5000$ everywhere.
We check $0\le a_t\le1$, $0\le4c_t\le174$ and for every feasible
178-term host step $d$,

$$
a_d+\sum_{j=1}^{44}(178-4j)c_{jd}/174\ge1.
$$

Indeed for $d=bu$ with $u\le5000$ the row is checked whenever
$177u<y$ or $y=0$. All $jd$ retain the same $b$.

The [endpoint verifier](../code/hosts.py) bounds the limit superior of

$$
\frac1{n^2}\sum_{t=1}^n\left(a_t n B_{178}(t/n)
       +c_t(n-4t)_+/174\right)
$$

by less than $1.0972\cdot10^{-5}$. For clarity, for listed prices
the calculation integrates the two functions at $t/n=us$ over
each row as in §3, using $B_{178}\le1/174$ on the unbounded row.
For $u>5000$ the additional unit price contributes the integral of
$B_{178}$ times the complementary periodic density
$1-P\sum_{u\le5000}1/u$ with the sum over the allowed small-prime
parts. The triangle series beyond $K=10000$ is bounded above by
$1/(2\cdot174^2 K)$ by integral comparison.

**Marked ranks.** For a test with start $i$ and step $t$, put
$k=1+\lfloor(i-1)/t\rfloor$. Mark it if $k=174r-\ell$ for some
$r\ge1$ and $0\le\ell<h$. Assign the test

$$
\min\{1,\ hc_t/174+a_t\mathbf1_{\rm marked}\}.
$$

A 178-term host of step $d$ has 174 consecutive ranks of step-$d$
tests, exactly $h$ marked. The uniform contributions survive clipping
everywhere. If the marked step-$d$ entries reach one they alone suffice.
Otherwise we obtain at least $h$ times the displayed price inequality.
This argument needs no marked contribution at larger relative steps.

For fixed $\ell$ the number of marks at step $t$ is $nB^{(\ell)}(t/n)$
where $B^{(\ell)}$ replaces $174r+3$ in $B_{178}$ by $174r+3-\ell$.
This follows by counting residues in which rank $174r-\ell$ and its
four successors fit. Each unit shift earlier increases the triangle
area from $1/(2c(c+1))$ to $1/(2(c-1)c)$, a difference of
$1/((c-1)c(c+1))$ with $c-1\ge174r$ for these shifts.
Using $a_t\le1$, nonnegativity of the differences and Riemann sums
over all steps gives the ceiling

$$
h\cdot1.0972\cdot10^{-5}
 +\binom h2\frac{5}{4\cdot174^3},
$$

since $\sum_{r\ge1}r^{-3}<1+1/8+\int_2^\infty s^{-3}ds=5/4$.
This is below $2.22\cdot10^{-5}$ and $4.54\cdot10^{-5}$
respectively. In particular, even using every local linear consequence
of the singleton list alone cannot recover §3 at $m=181$.
The ceilings do not apply to a joint constraint on overlapping hosts
or additional restrictions on patterns with several hits.

For a finite obstruction to the next extension, on $[182]$ declare
just the four tests of step one starting at 6 through 9 to be hits.
Every host of length 178 through 181 has step one and contains all
four. Thus even the Boolean local rules here cannot force a fifth
hit on 182 terms. This pattern is only a formal assignment of hits.
It has no claimed two-color realization.

## 5. The minimum stays at four at length 182

The following coloring attains four hits on 182 terms, with a
different set of positions from the formal pattern in §4.

```text
1000110010000111010001011011110111100010111000010000100001110
1000111101111011010001011101001000010000111010001011011110110
100010111010010000100101110100011110111101101000101110000100
```

Its hits are $(6,9),(5,27),(2,44),(3,44)$, even including step 45.
So $A(182;5)=4$ by §2. Appending a zero adds just $(7,44)$.
The program `code/plateau.py` checks both lists. It also explores
single changes preserving four hits of steps at most 44. There are
969 words reachable this way from this witness and every one forces
another hit at either end. That experiment alone cannot rule out
other components.

**Testing length 183.** To prove $A(183;5)=5$ it suffices to
test both extensions of every length-182 word with four hits of
steps at most 44. Consider such a word. The two length-181
windows each require four such hits
by §2. Thus all four must lie in the middle 180 terms. Neither
outside position can belong to a counted hit.

Orient the word so that the odd positions have no more internal
hits than the even positions. Their internal count $q$ is then at
most two. If $q=2$ the other class must have two as well, so no
hit can meet both classes. This last pruning uses the choice of
the **smaller** class. For $q=0,1$ we do not need to enforce the
ordering in the search.

Repeat the two recursions in §2 with $m=182,H=4$. Ignore step 45.
Inside a parity class the possible steps are 1 through 22. In the
first recursion, a digit costing two is allowed only with two units
left. The final digit is position 1 in the full word. At this digit
require cost zero. In the completion recursion assign prohibitive
cost five to every test involving either endpoint and, when $q=2$,
to every test meeting both classes. Other tests have cost one as
before, and the completion budget is $4-q$. Every putative coloring
has a representative considered by this search, by the orientation
and endpoint arguments. All completions are scanned again and
tested at both ends as in §2. The counts below are for the search
representatives. Two orientations may both survive.

| First-class hits | First classes passing the endpoint check | Completions |
| ---: | ---: | ---: |
| 0 | 50,988 | 301 |
| 1 | 428,465 | 1,180 |
| 2 | 2,543,195 | 0 |

Every completion forbids both colors at both ends. This proves
the lower bound at 183, even counting only steps at most 44.
Apply §3 with $m=183$, $a=179$ and multiplier five in place of
$m-177$. The right side exceeds $30.65\cdot10^{-6}$. The same rows still control all conflicts
because the relative steps remain bounded by 44.

**Length 184.** We can still attain five hits.

```text
00100001110100011110111101101000101110100100001001011101000111
10111101101000101110100100001001011101000101101111011010001011
100001000010000111010001111011110110100010111000010011000100
```

The hits are $(141,9),(70,27),(4,44),(5,44),(7,44)$.
The length-183 result gives the matching lower bound. Prepending a
one adds just the new hit $(1,9)$, with the old starts shifted by
one. Thus $5\le A(185;5)\le6$. These upper witnesses use the full
range of steps, as checked by `plateau.py`.

**Further limitation.** Add the minima through 184 to the second model of §4,
using relative steps at most 44.
Use $h=5$ in the marked-rank argument. We check $5c_t\le174$.
The earliest rank now uses $\ell=4$, so $c-1\ge174r-1\ge173r$
in the area difference. The resulting ceiling is

$$
5\cdot1.0972\cdot10^{-5}+\binom52\frac{5}{4\cdot173^3}
<5.73\cdot10^{-5}.
$$

The same ceiling still holds if each host of length 178 through
182 is given any further valid exclusions of patterns of weight below five,
as long as every pattern of weight at least five is allowed. Indeed
the fractional assignment lies in the convex hull of these latter
patterns on each such host, by §4.

At the Boolean level, declaring just five hits of step one at starts
8 through 12 in 185 terms passes all these individual host rules
through length 184. Yet a coloring with those hits would make
positions 8 through 16 monochromatic and thus also force $(8,2)$.
This illustrates exactly what the relaxation loses.

## 6. Reproduction

From the repository root with Clang or GCC supporting unsigned
128-bit integers and Python 3.10 or later, run

```sh
cd problems/1186/code
c++ -O3 -std=c++17 -pthread rare.cpp -o /tmp/rare1186
/tmp/rare1186 178 4 > /tmp/rare178.txt
diff rare-178.txt /tmp/rare178.txt
/tmp/rare1186 180 4 > /tmp/rare180.txt
diff rare-180.txt /tmp/rare180.txt
/tmp/rare1186 182 7 > /tmp/rare182.txt
diff rare-182.txt /tmp/rare182.txt
python3 -B rare.py
python3 -B plateau.py
```

The last argument to the binary is the worker count. The last
search is the longest. It reports progress to standard error. The
diffs should be empty. Python checks the witnesses, the single-flip
experiment and rational inequalities. It does not replace the three
exhaustive searches.
