# A payment audit and a disjoint part of Koch's exterior packing

David Rosa · Erdős 302 · 22 December 2026 · Developed with OpenAI Codex (GPT-6)

For the reciprocal-triple problem a cover of $[1,N]$ meets every
triple of distinct positive integers with $1/x=1/y+1/z$.
The minimum cover size is $N-f(N)$. Densities below count omissions
divided by $N$, with errors tending to zero.

**Result.** In addition to the entire [exterior construction](exterior.md)
and all triples internal at prime 5003, a cover must spend at least
$0.000000035718269919384439$ on a subset of
[Koch's November packing](https://doi.org/10.5281/zenodo.24447987).
This subset also avoids the exterior rows in
[Khanukov v0.3](https://doi.org/10.5281/zenodo.24457000).
Under the inputs of [the independent reconstruction](overlap.md#4-a-separate-reconstruction-without-the-outside-count-hypothesis)
this gives
$$
 \limsup f(N)/N\le 0.828333428487664 .
$$
This small improvement to that reconstruction uses no iteration 23 global
coefficient. The proposed ceiling 0.827495987423160 remains unproved.

## 1. Testing reciprocal heights on a published list

Use Koch's Upper_Computation.zip, Manuscript.md §5. For primes
$160000<u<m<v\le10^6$ with $u+v=2m$ and $v<3u$, visit $v$
in increasing order and $u$ in decreasing order. Accept if none of
the three unordered pairs has appeared in an accepted row.
The primitive shape is $(uv,2um,2vm)$, since the primes are distinct
and odd. Its height is $2vm$. Koch uses multiples by
$$
 k=bd,\qquad 2vm\le N/k<6um,
$$
where every prime dividing $d$ exceeds $v$, and $b=1$ or $b=q^j$
for a prime $5003<q\le160000$ and $j\ge1$.

The [enumeration](../code/ledger.cpp) gives 69,490,200 distinct
shapes. The sum of reciprocal heights is at least
$0.000132740566440651217323$. Even using this lower estimate as input,
the uniform charge from [the repair criterion](templates.md#3-repairing-exceptional-shapes)
exceeds 28.519994491 per million. Thus applying the sufficient test
to the whole list fails. This says nothing by itself about the actual
loss. We can instead retain part of the list using its scale restrictions.

## 2. Two disjoint classes

Every vertex recovers its pair from its two smallest prime factors
above 160000, hence the row, position and multiplier. The triples are
therefore vertex-disjoint. The smooth parts through 5003 are $1,2,2$.
The label 1 is in no ordinary triple and the two labels 2 have
block heights strictly below 6, the first possible maximum for 2.
All these vertices avoid internal incidences. They have at most one
**distinct** prime in $(257,160000]$. The exterior rows in
[Khanukov's construction](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex#L197-L201)
have two distinct primes in this interval, including after
[scaling](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex#L254-L258).

Let $E_N$ denote the vertices of our full exterior construction.
Retain the following Koch triples.

* If $j\ge2$, each vertex has at least two prime factors counted with multiplicity
  in $(257,160000]$. All vertices of $E_N$ avoid this condition.
* For $b=1$ or $j=1$, require that $u,v$ belong to the same interval
  $(160000,250000],(250000,500000]$ or $(500000,1000000]$.
  Write this interval as $(a,F]$. Require also that $d$ have a prime
  factor at most $F$.

In the second class each vertex has at least three prime factors in
$(160000,F]$ and none in $(160000,a]$. In $E_N$ every nonprogression
vertex has at most two such factors through $F$, since the residual
multiplier is free through 14000000. A progression vertex has exactly
two primes above 160000 through its own tier cutoff and its residual
multiplier is free through that cutoff. A cutoff below $F$ is at
most $a$, impossible by the empty interval. A cutoff at least $F$
is impossible by the three factors. Thus no retained vertex lies in
$E_N$.

## 3. Accounting

Write $\rho(x)=\prod_{p\le x}(1-1/p)$ over primes and put
$$
 W=\frac1{2vm}-\frac1{6um},\qquad
 S=1+\sum_{5003<q\le160000}\frac1q,\qquad
 T=\sum_{5003<q\le160000}\frac1{q(q-1)}
$$
with prime sums. The two classes pay respectively
$W\rho(v)T$ on every row and $W(\rho(v)-\rho(F))S$ on same-interval
rows. This follows by periodic counting for each fixed $b$ and
exhausting prime powers from below by finite sets.
The [integer calculation](../code/ledger.py) rounds each reciprocal
inward for $W$, down for $S,T$, and uses successive lower and upper
Euler products for the difference, all on the $10^{-24}$ grid.
It accumulates products exactly before the final division. The two
classes pay at least 54768858159149 and 35663501061225290 units of
$10^{-24}$. Their sum gives the result by subtraction from
0.828333464205933.

The same calculation with $W\rho(v)(S+T)$ gives at least
3568286544785562704 units, covering Koch's booked 3568286544754718762
units with slightly different rounding. **If** that payment is a
separate additive term whose other terms avoid our new rows and the
retained part, replacing it by just the two classes costs at most
3.532568274835334323 per million. This leaves 0.822048699164665677
per million of the original loss allowance. We have no evidence
identifying this particular payment with iteration 14 or 17.

## 4. How much of the parent payment can be recovered?

Use the [frontier definitions](frontier.md#1-what-must-be-assumed).
Let $I_N$ be the incident vertices of internal blocks at 5003
of height at most $H=17800000$. From the
[exact parent coefficient](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/data/parent.json)
and the supplied profile $R$, the hypothesis requires outside $I_N$
$$
 A=1-C_{23}-\rho(5003)\sum_{h=1}^H R(h)/(h(h+1)).
$$
This defines a target without proving that it was earned there.
Use the paid values through 115000. Sum the remaining part before
multiplication by $\rho$ as
$$
 \frac{R(115000)}{115001}
 +\sum_{115000<b\le H}\frac1b-\frac{R(H)}{H+1}
$$
where $b$ runs through threshold births with multiplicity.
Rounding down positive terms and up the amount subtracted gives
an upper estimate for $A$.

Independently, let $U(h)$ be the final merged rank in the
[670-stage reconstruction](overlap.md#4-a-separate-reconstruction-without-the-outside-count-hypothesis).
From its integrated lower estimate subtract
$$
 \rho(5003)\sum_{h=1}^H U(h)/(h(h+1))
$$
using an upper estimate of this sum. What remains is a lower bound
for internal payments in blocks above $H$ by the same telescoping
identity. This subtraction removes the actual merged lower ranks,
including any excess over the frontier ranks. Each of the $H$
terms costs at most one unit of $10^{-24}$ in upward rounding.
Add the v0.3 exterior credits as in the reconstruction. These recovered
payments avoid $E_N$. The surviving Koch credit of section 3 is held
separately here since its provenance in the parent is unknown.

| Quantity | Directed estimate |
|---|---:|
| Required outside count $A$ | $\le 0.030104563871314$ |
| Recovered internal tail | $\ge 0.029080266728018$ |
| Tail plus v0.3 exterior | $\ge 0.029261573395267$ |
| Difference using unrounded values | $\le 0.000842990476046$ |

This difference is a gap between estimates. It neither measures
overlap nor allocates a specific amount to iteration 14 or 17.

**Using the merged rank inside.** In 311243 heights through $H$,
$U$ exceeds the frontier rank $Z$. Under the outside-count hypothesis
and the reconstruction’s finite rank assumptions, we can use $U$ on $I_N$ since every internal triple at these heights
is supported there. This time round $A$ down, adding a grid unit to
each positive term of the profile sum before subtraction (the program
allows the larger count of all paid entries plus all births).
Rounding $U$'s integral down gives
$$
 1-A-\rho(5003)\sum_{h=1}^H U(h)/(h(h+1))
 \le 0.827549194928295 .
$$
With the [repair hypothesis](templates.md#4-a-sufficient-test-for-the-inherited-payments)
for the height variant at cutoff 160000, the ceiling becomes
$0.827491632421802+0.214855151340\sum_{\sigma\in X}1/c_\sigma$.
Thus **4.355001358 per million** would suffice as a loss allowance.
No such bound follows from the numerical parent inputs alone.
The [draft replay report](https://github.com/khanukov/erdos302/pull/29)
leaves the iteration 14 scalar and iteration 17 data feeding iteration
19 unresolved. The November packing cannot fill this gap on its own.

## 5. Replay

From the problem directory follow [the earlier input instructions](overlap.md#5-replaying-the-reconstruction)
including the frontier compiler step. Add the pinned parent file.
The first computation is independent of those inputs.

~~~sh
c++ -O3 -std=c++17 code/ledger.cpp -o /tmp/ledger302
python3 code/ledger.py /tmp/ledger302
base=https://raw.githubusercontent.com/khanukov/erdos302/e1fc08de7105d35fb434a67c708b32d666ef7566
curl -fLsS "$base/upper-v0.4/data/parent.json" -o inputs302/parent.json
c++ -O3 -std=c++17 code/rebuild.cpp -o /tmp/outside302
python3 code/balance.py /tmp/outside302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz
~~~

The ledger test uses an independent set of pairs through 900 before
the full bit-array sweep. At each $v$ the columns are $v$, row count,
same-interval count, reciprocal height sum, width sum and same-interval
width sum. The last three are in grid units. All sums fit signed
128-bit integers even with $10^6$ terms of size $10^{24}$ per output
row. The second program checks the earlier 670 mass rows and reports
the integrated inside sum before multiplication by the prime product,
2163232422974076965899380 grid units. These checks assume the earlier
finite ranks and packing certificates as specified in the reconstruction.
