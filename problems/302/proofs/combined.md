# Combining prime paths with Koch's smooth blocks for Erdős 302

David Rosa · 22 December 2026 · Developed with OpenAI Codex (GPT-6)

Let $f(N)$ be the largest size of a subset of $[1,N]$ avoiding distinct
$a,b,c$ with $1/a=1/b+1/c$. A cover meets every such triple.
This note answers [k3awka](https://erdosproblemaday.com/submission/k3awka).

The [external review](https://erdosproblemaday.com/submission/3ka43d)
verified both conditional inequalities and independently recomputed the
six integrals. The imported Khanukov and Koch ledgers remain unchecked
by the reviewers.

**Conditional result.** Keeping all of [Koch's November certificate](https://doi.org/10.5281/zenodo.24447987)
gives $\limsup f(N)/N < 0.830302$. Keeping its two internal improvements
and replacing its last exterior contribution gives
$$
\limsup f(N)/N < 0.830300.
$$
Both improve the November value $0.830311602828140$. Neither establishes
a record. [Koch v2.0, p. 3](https://doi.org/10.5281/zenodo.25133152)
discusses $0.830073026093017$, a Khanukov draft at $0.827558217636098$
and a conditional combination at $0.827498141106223$. We have no
disjointness argument for adding our credit to those stronger estimates.

## Imported support

Use regions A and D from [the path note, section 1](prime-paths.md).
Set $P=5003$, $L=160000$, $M=10^6$, $B=5\cdot10^6$.
A vertex belongs to A if it is incident to a triple with all three
entries sharing the same part free of primes through $P$ (strip off all
prime powers through $P$). D contains the vertices with at least two
prime factors in $(257,L]$, counted with multiplicity.

We assume each cover spends at least $(1-C_*)N-o(N)$ vertices in
$A\cup D$, where
$$
C_*=0.830783022366178-0.000337429064695112-0.000130422186798795.
$$
The first number rounds up [Khanukov's coefficient](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex#L292-L308).
His exterior rows carry two primes in $(257,L]$. Koch's sections 4–6,
Table 1, round down the two gains from improving the internal profile.
Restricting a cover to incident vertices still covers every internal
edge, so these internal charges remain in A. We rely on the cited
computations and support properties without replaying their ledgers.

For the first bound we additionally assume Koch's full November estimate
on the union of those regions and his section 5 rows. Each vertex of
these last rows has odd $P$-smooth part 1 and two least prime factors
above $L$ at most $M$. Indeed the row multiplier is free of primes
through its largest row prime except for an optional prime power
from $(P,L]$. Some of our earlier paths can therefore overlap these rows.

## A partition by the third prime

Take the 1,140 odd labels $t$ of [section 2](prime-paths.md#2-new-vertices)
with $I(t),I(2t)\ge6t$, where $I(x)$ is the least maximum of a triple
containing $x$ (infinity if absent). Allow $r=1$, and also a single
prime $P<r\le L$ if all primes of $t$ are at most 257.
For a cutoff $H$ and primes $L<p<w<q\le H$, $p+q=2w$, $q<3p$, use
$$
 trd(pq,2pw,2qw),\qquad 2qw\le N/(trd)<6pw
$$
with $d$ free of primes through $H$. These are reciprocal triples.
The rough parts are $rd$ times $pq,pw,qw$, each at least $rdpw$.
Thus block heights are below $6t$, excluding A. The restriction on $r$
and the label construction leave at most one factor in $(257,L]$,
excluding D.

Take successive cutoffs
$$
250000,\quad 500000,\quad M,\quad 2000000,\quad B.
$$
At each except the last require $d$ to have a prime divisor at most the
next cutoff $H'$. The two least prime factors above $L$ of any vertex
are its row pair. The third, with multiplicity and infinity for absence,
is in $(H,H']$ or above $B$ at the last cutoff. Hence the cutoff is
unique even when two rows share a pair. The odd $P$-smooth part gives
$t$, the part supported in $(P,L]$ gives $r$, and removal of these,
the factor 2 if present and the row pair gives $d$.
All collisions are internal to a single $(H,t,r,d)$.

Write $\rho(H)=\prod_{\ell\le H,\ \ell\ {\rm prime}}(1-1/\ell)$.
By periodicity the allowed $d$ have density $\delta_H=\rho(H)-\rho(H')$
or $\rho(B)$ for the last cutoff. For a fixed interval of $trd/N$ of
length $h$ inside the active range their count is $Nh\delta_H/(tr)+O(1)$.
Only finitely many intervals and multipliers $(t,r)$ occur independently of $N$.

## Integration and two ways to combine

Let $W(J,H)$ be the integer path integral of [sections 3–4](prime-paths.md)
for row primes in $(J,H]$, with unit $U=10^{20}$. The odd entry is
private and each even pair can be shared only by consecutive rows of
the same gap. Thus a run of $m$ active rows forces $\lceil m/2\rceil$
omissions by taking alternate rows. The code shrinks each interval of
$trd/N$ to the grid by rounding both ends inward, then sums widths of
intersections of consecutive rows with signs $+,-,+,\ldots$ by list
length. A run contributes $m-(m-1)+\cdots=\lceil m/2\rceil$ pointwise.
Dropping rows at the rounding step can only lower the cover requirement.

Write $S_1$ and $S_+$ for the sums of $1/(tr)$ over allowed pairs with
$t=1$ and $t>1$ respectively.

* Keep Koch's entire certificate. Use only $H=B$. For $t>1$ the odd
  smooth part excludes overlap with section 5. For $t=1$ restrict the
  row primes to $(M,B]$, excluding overlap by the two least primes above
  $L$. The extra density is at least
  $\rho(B)(S_+ W(L,B)+S_1 W(M,B))/U$.
* Replace Koch's section 5. Use every cutoff. The extra density beyond
  the imported $1-C_*$ is at least
  $(S_1+S_+)\sum_H\delta_H W(L,H)/U$.

## Reproduction

From the problem directory run

~~~sh
c++ -O3 -std=c++17 code/paths.cpp -o /tmp/paths302
python3 code/combined.py /tmp/paths302
~~~

[The checker](../code/combined.py) first compares three small integrals
to direct sweeps. It brackets each Euler product by rounding down and
up after each multiplication on a $10^{-30}$ grid. In a difference it
subtracts the upper endpoint from the lower estimate for the larger
product. Extra prime reciprocals are rounded down individually.
All subsequent bounds use integers or fractions.

| Lower cutoff | Upper cutoff | W |
|---:|---:|---:|
|160000|250000|917833248331714|
|160000|500000|4141050319388086|
|160000|1000000|7271769024453670|
|160000|2000000|9974465853099499|
|160000|5000000|13009841219746261|
|1000000|5000000|4279939082379122|

In units of $10^{-15}$ the two credits rounded down are 9,940,439,062
and 15,640,095,084. Subtracting the unrounded rational lower bounds
from the respective inputs and rounding up to 15 decimal places gives
upper bounds 0.830301662389078 and 0.830299531019600.
The optimum remains undetermined.
