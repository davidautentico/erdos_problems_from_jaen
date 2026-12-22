# Removing overlap by height in Erdős 302

David Rosa · 22 December 2026 · Research note developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ avoiding distinct
$a,b,c$ with $1/a=1/b+1/c$. Subject to the profile and accounting
hypotheses below, we obtain
$$
\limsup_{N\to\infty} f(N)/N < 0.827550.
$$
Under the stated hypotheses this improves the draft v0.4 figure
0.827558217636098. The new numerical contribution is the gain above
height 285,000, at least **2.153683063 omissions per million**.

The [external review](https://erdosproblemaday.com/submission/hkw8dj)
verified the conditional calculation, including a separate enumeration
through all 17,800,000 heights. The reviewers left the inherited
accounting, rank inputs and support exclusions unchecked.

**Scope.** [Koch v2.0](https://doi.org/10.5281/zenodo.25133152),
Supplement U, upper/README.md, describes 0.827498141106223 as an
exploratory comparison. It gives no certificate for its twelve proposed
exterior contributions. We exclude those twelve contributions entirely
from the result above. We give a separate compatibility test below.
We claim neither an unconditional record nor the exact density.

## 1. What must be assumed

Write $P=5003$. Every integer factors uniquely as $ms$ with $s$
$P$-smooth and $m$ free of primes through $P$. The height of the block
with fixed $m$ is $h=\lfloor N/m\rfloor$. Its internal triples divide
by $m$ to give the reciprocal triples on the $P$-smooth integers
through $h$. Write $\tau(h)$ for their minimum cover size. Only vertices
incident to these triples are needed to realize any internal lower bound.

Use [Khanukov's draft](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/PROOF.md)
and [its verifier](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/verify24.py#L39-L56).
Set $D=285000$, $H=17800000$.

* Let $R(h)$ be paid23 through 115000 and thereafter the number of
  previous-thr entries at most $h$. Let $B(h)$ be the maximum of $R(h)$
  and all terminal ranks at prime 5003 recorded through $h$ for $h\le D$.
  Above $D$ use $B(h)=R(h)$. Assume $B(h)\le\tau(h)$ through $H$.
* Assume the inherited accounting permits replacing these internal
  charges by stronger ranks. Precisely, for every sequence of covers, with
  $\rho=\prod_{p\le P,\ p\ {\rm prime}}(1-1/p)$, assume the omission
  density (number omitted divided by $N$) outside the incident vertices
  of blocks of heights $1$ to $H$
  is at least
  $1-C_{23}-\rho\sum_{h=1}^H R(h)/(h(h+1))$
  up to $o(1)$, where $C_{23}$ is the iteration 23 coefficient.
  The v0.4 arithmetic uses
  $C_{23}-u\le0.827558217636098$, $u=26187716648192/10^{18}$.
  The scalar bound by itself cannot justify adding credits.
* Assume Koch's upper/base-profile.tsv bounds $\tau$ from below through
  100000 and his finite/b390395.txt lists exact ordinary $f(n)$ through
  1781. These are the only two Koch tables used. The first is a rank
  table, the second is a table of independent set sizes.

These are imported hypotheses. The [draft replay report](https://github.com/khanukov/erdos302/pull/29)
describes gaps in earlier provenance. The checker pins the five input
files and checks the v0.4 increment arithmetic, without verifying the
underlying witnesses or inherited support exclusions.

## 2. Two ways to extend a rank

Write $I(x)$ for the first height at which $x$ belongs to an internal
triple. For a triple $e$ of maximum $h$ put $j(e)=\min_{x\in e} I(x)$.
All its vertices are absent from the incident set at $j(e)-1$.
Restricting a cover at $h$ to that earlier incident set and charging
one more vertex on $e$ proves
$$
\tau(h)\ge \tau(j(e)-1)+1.
$$
This allows a delay between first incidence and completion of the
triple. Only the largest $j(e)$ at each $h$ is needed for a monotone
rank profile. This extends the fresh-edge step in v0.4.

There is also a jump test. For an odd prime $q\le P$ and $h=qn$
with $2n<q+1$ and $n\le1781$, no triple through $h$ crosses between
multiples and nonmultiples of $q$. Indeed every ordered triple has form
$$
d(uv,u(u+v),v(u+v)),\qquad (u,v)=1,\quad 1\le u<v,
$$
by reducing $b/c=u/v$ and using integrality of $bc/(b+c)$.
If $q$ divides $uv(u+v)$ then $v(u+v)\ge q(q+1)/2$ since
$u+v\ge q$ and $v>(u+v)/2$. Thus $q$ can occur only in $d$.
The nonmultiple part is unchanged from $h-1$. Dividing the multiples
by $q$ gives the ordinary problem through $n$ since $n<P$.
Consequently
$$
\tau(h)-\tau(h-1)=1-f(n)+f(n-1).
$$
This uses the short prime split from the two earlier works directly
at the terminal stage. Let $J(h)=1$ if at least one such test detects
a jump, zero otherwise.

Start with $Z(0)=0$. For increasing $h$ take the maximum of

* $B(h)$ and Koch's available rank at $h$,
* $Z(h-1)+J(h)$,
* $Z(j(e)-1)+1$ over the triples just completed.

Induction gives $Z(h)\le\tau(h)$ and monotonicity. Competing witnesses
at one height are never added. Even if a prime split detects the very
same edge as the first-incidence test, the increase is charged once.

## 3. Accounting

Roots of height $h$ occupy $(N/(h+1),N/h]$. Periodicity gives
$\rho N/(h(h+1))+O_P(1)$ such roots. There are finitely many heights
in this calculation. Different roots give disjoint vertex sets.

The v0.4 verifier rounded each positive constant interval of $B-R$
down after multiplying its mass by $5/76$. Thus replacing this factor
by $\rho$ recovers at least $u(76\rho/5-1)$, as already observed by
Koch. The additional rank credit on a height interval $[a,b)$ of
constant $Z-B=d$ is $\rho d(b-a)/(ab)$. The program rounds the
rational factor before $\rho$ down on a $10^{-24}$ grid. At $D+1$
it splits any straddling interval. This gives the following lower
bounds in units of $10^{-15}$.

| Source | Units |
|---|---:|
| Product correction | 5,210,871 |
| Rank increase through 285000 | 6,863,429,484 |
| Rank increase from 285001 through 17800000 | 2,153,683,063 |

**Attribution.** [Koch v2.0, Supplement U](https://zenodo.org/records/25133152/files/Erdos302-Supplement.zip)
already estimated the product correction and compatible ranks together
at about 6.87136 omissions per million (upper/README.md, “Results and
dependencies”). Our first two displayed rows sum to 6.868640355 per
million. Both round to 6.87. We provide a reproducible calculation of
this earlier contribution and claim no priority for it. The third row
extends the comparison to later heights.

Subtracting the three displayed lower bounds from the rounded v0.4
input gives 0.827549195312680. The checker using unrounded credits
rounds up to 0.827549195312679.

**Compatibility with the exploratory estimate.** Suppose a certificate
for 0.827498141106223 charges at most $R(h)$ per block for
$D<h\le H$ and all its other charges avoid the incident vertices of
these blocks. It suffices that every sequence of covers have lower
omission density outside those incident vertices at least
$1-0.827498141106223-\rho\sum_{D<h\le H}R(h)/(h(h+1))$.
Then the third row alone yields an upper bound of
0.827495987423160. An earlier height used to derive $Z(h)$ is an
inequality within the very same block, so this implication is unaffected
by stronger payments in shorter blocks. It requires the rank hypotheses
of section 1. We cannot check the outside hypothesis for the twelve
unpublished contributions. In particular we do not subtract the first
two rows again from Koch's figure.

## 4. Replay

From the problem directory with Python 3.9+ and a C++17 compiler run

~~~sh
mkdir -p inputs302
base=https://raw.githubusercontent.com/khanukov/erdos302/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/data
for file in paid23.xz previous-thr.xz terminal.xz
do
    curl -fLsS "$base/$file" -o "inputs302/$file"
done
curl -fLsS https://zenodo.org/records/25133152/files/Erdos302-Supplement.zip -o inputs302/koch.zip
c++ -std=c++17 -O3 code/frontier.cpp -o /tmp/frontier302
python3 code/frontier_test.py /tmp/frontier302
python3 code/frontier.py /tmp/frontier302 inputs302 inputs302/koch.zip
~~~

[The C++ sweep](../code/frontier.cpp) enumerates triples twice, first
for incidence times and then for the best predecessor at each height.
Testing smoothness of $u$ and $dv(u+v)$ suffices by the parametrization.
All vertex computations stay below $2^{31}$ with the stated cap.
[The driver](../code/frontier.py) reconstructs the baseline, supplies
only Koch anchors that improve it, and integrates changes in the excess.
[The small test](../code/frontier_test.py) uses divisor pairs instead
and compares six profiles through 50 with exact cover search.
