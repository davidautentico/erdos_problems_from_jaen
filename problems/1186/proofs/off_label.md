# A coloring obstruction to the residue restriction in Erdős #1186

David Rosa · Partial result · 23 December 2026

A test is a five-term arithmetic progression of positive step $t$.
A hit is a test whose points have the same color. Let $r$ be the
exponent of 11 in $t$. The label of a test is the set of its five
residues $\lfloor i/11^r\rfloor\bmod 11$ as $i$ ranges over its
points. Put $C=\{0,2,5,8,10\}$. This is the sole label retained by
the [conditioned model](conditioned.md#2-support-and-global-second-moments).

**Theorem.** Choose any one of the 55 possible labels $B$. In
every two-coloring of $[n]$, the number of hits whose label differs
from $B$ is at least
$$
\frac{2}{2696595}n^2-O(n).
$$
Thus no choice of within-label correlations alone can describe all
hits of a genuine coloring. This is a restricted count. It does not
improve the project's lower bound on the total number of hits.

## 1. The finite input

Every two-coloring of $[178]$ has a hit of step **other than 33**
whose points reduced directly modulo 11 give a set different from $C$. Here the residues are taken
**before** division, so hits at steps 11, 22 and 44 also count.
The following exhaustive computation proves the claim without any
earlier finite minima.

Use zero-based indices for the search. Skip all tests of step 33 and all tests with
mask $\sum_{s\in S}2^s=1317$, where $S$ is the set of residues of
their **one-based** points. Fix the 89 even indices first, with
index zero colored zero by color symmetry. Generate their colors
in increasing order. For the first fourteen bits try all 8192
possibilities with leading zero. In these bits an internal test has
original step 2, 4 or 6, none of which gives $C$. Intersect the
bit string and its shifts through four steps, for each color and
each of the three possible spacings. Reject any hit. This leaves
4222 prefixes.

With $k$ fixed bits and the last bit at the low end of $x$, a new
bit of color $c$ is forbidden at spacing $h$ if the four bits at
indices $jh-1$ of $x$, $1\le j\le4$, are all $c$ and the new
test was not skipped. Try both colors using every $1\le h\le k/4$.
For $h\le16$ a table gathers input bits $jh-1$ into positions
$h-1$. Each map is checked on every single-bit input and is an
OR of bit selections. Larger spacings use direct shifts. The
allowed mask for $k$ records exactly the skipped internal tests
ending at index $2k$. Each internal test is considered once.

For each completed even class, visit odd indices $2i+1$ in the
order $i=44,45,43,46,42,\ldots,88,0$. For every unskipped test
with at least one odd index, consider each color separately.
If all even-indexed members already have that color, prohibit all
the remaining members taking it. This includes both prohibitions
for a test entirely on odd indices. At its last odd member in that
order, reject the color if every earlier odd member matches it,
using a mask on the earlier positions. Thus a surviving leaf
would give exactly a counterexample.

The program counts 4,328,935,307 prefix visits from depth fourteen,
81,888 complete first classes and 365,810,954 visits in the second
class including its roots. No leaf survives. The verifier checks the
counts and aborts on a leaf. Reproduce from the repository root with
C++17 and unsigned 128-bit integer support, adjusting the worker count
if needed.

```sh
c++ -O3 -std=c++17 -pthread problems/1186/code/off_label.cpp -o /tmp/off1186
/tmp/off1186 3
```

An [independent verifier](../code/off_label_check.cpp) uses
one-based endpoints and explicit four-point masks in the first
class. The two orientations tracing $C$ end at residues 0 and 10
for steps congruent to 3 and 8 respectively. It reports the same
counts at depths 14 and 89, the sum from 14 through 89 and the
second-class visits. A surviving word causes exit status 1.

```sh
c++ -O3 -std=c++17 -pthread problems/1186/code/off_label_check.cpp -o /tmp/check1186
/tmp/check1186
```

## 2. Passing to the interval

Every label has the form $B=v+uC$ modulo 11 for some unit $u$.
Indeed $C$ is traced by the progression starting at 10 of step 3,
and affine maps take this to any five-term progression with
nonzero step modulo 11. The only possible steps tracing $C$ are
$3$ and $-3$. This can be checked by listing the four differences
from each member of $C$ to the others and testing the next three
terms. Each possible step determines the start uniquely, since
a nonzero translation cannot fix a proper nonempty subset. Thus
each label has two representations as a progression and there are
$110/2=55$ labels.

Use oriented 178-term hosts
$$
a,a+d,\ldots,a+177d\quad\text{inside }[n],\qquad
d\equiv u\pmod {11},\qquad a\equiv u+v\pmod {11}.
$$
Both signs of $d$ are allowed. Host index $i$ maps to a point
congruent to $ui+v$ modulo 11. Take a hit guaranteed in §1 on this
host. If its relative step $j$ is prime to 11, its label differs
from $B$ by the choice of residues. Otherwise $j/11$ is 1, 2 or 4.
After division, the step modulo 11 in host order is $(j/11)u$,
which cannot be $\pm3u$. Again the label differs from $B$.

Fix a hit of positive step $t$ charged this way. For each possible
relative step $j$ and sign of $d$, the host step and the first
point of the hit in host order are determined. The first index $i$
lies in one residue class modulo 11 and $1\le i\le178-4j$. So
there are at most $\lceil(178-4j)/11\rceil$ possible starts.
If $11\nmid t$, write $t/u\equiv\pm r\pmod{11}$ with
$1\le r\le5$. We must have $j\equiv\pm r$ and each $j$
determines the sign. Summing the ceiling over $j=r+11h$ and
$j=11-r+11h$ for $0\le h\le3$ gives respectively
$68,68,72,68,68$ for $r=1,2,3,4,5$. If $11\mid t$ then
$t/11\equiv\pm(j/11)u$ determines both $j$ and the sign
uniquely among the permitted possibilities. There are at most
$\lceil134/11\rceil=13$ starts. Thus every hit has charge at most 72.

**Averaging orientations.** Since $10-C=C$, also use
$(-u,v+10u)$ in place of $(u,v)$, giving each host family
weight one half. For $r=3$ orient the hit to have step $3u$
modulo 11 and write its first point as $ux+v$ modulo 11.
In the first family, the first host index of the hit is congruent
to $x$ for $j=3+11h$ and $x+1$ for $j=8+11h$, since the last
point is $u(x+1)+v$ modulo 11. Counting indices in $[1,178-4j]$
now gives a charge bound of
$$
64+4\mathbf1_{x=1}+4\mathbf1_{x\in\{0,1,2\}},
$$
with residues understood modulo 11. Indeed the remainders for
the two ranges after division by 11 are 1 and 3. In the other
family the order reverses, replacing $x$ by $9-x$. The extras
cannot occur in both. The average is at most 68 for this case
and hence for every $11\nmid t$.

For $11\mid t$ the unique possible $j$ is the same in both
families. For $j=11$ the first index residues now have the
form $x$ and $10-x$ since the hit points coincide modulo 11.
Only one can lie in $\{1,2\}$, the two extra residues among
134 indices. Thus the average is at most $25/2$. For $j=22,44$
each charge is already at most nine.

For each eligible signed step with $177|d|<n$ there are
$(n-177|d|)/11+O(1)$ eligible starts. The positive magnitudes
lie in two residue classes $\pm u$ modulo 11, with exactly one
eligible sign each. Summing the arithmetic series gives
$n^2/(121\cdot177)+O(n)$ hosts per family.

Let $T(n)$ be the minimum count outside $B$ and $V$ the number
among these hits with $11\mid t$ in a minimizing coloring. Then
$$
n^2/(121\cdot177)-O(n)\le68T(n)-(111/2)V.
$$
For $m=\lfloor(n-10)/11\rfloor$ and each $0\le s\le10$,
restrict the coloring to $11q+s$, $1\le q\le m$. These eleven
copies are disjoint. A hit in the $q$ coordinates has exactly the
same label when lifted, since the exponent of 11 in the step
increases by one and the last digit $s$ is discarded. Hence
$V\ge11T(m)$. It follows that
$$
T(n)\ge n^2/1456356+(111/136)\,11T(m)-O(n).
$$
Induction gives $T(n)\ge c n^2-Kn$ with
$c=(1/1456356)/(1-111/1496)=2/2696595$. Indeed
$11m^2=n^2/11+O(n)$ and $11m\le n$, so the inherited linear
error is at most $(111/136)Kn$. Choose $K$ large enough to absorb
the remaining linear error and the finitely many initial cases.
