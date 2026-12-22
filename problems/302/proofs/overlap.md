# Which inherited omissions can overlap the exterior rows?

David Rosa · Erdős 302 · 22 December 2026 · Developed with OpenAI Codex (GPT-6)

A cover meets each triple of distinct positive integers through $N$
satisfying $1/x=1/y+1/z$. Its minimum size is $N-f(N)$.
For a prime cutoff $b$, write $A_b$ for the vertices incident to a
triple all three of whose entries have the same part free of primes
through $b$. Equivalently, on dividing the triple by its common gcd,
all remaining prime factors must be at most $b$.

Set $P=5003$ and $L=160000$. Write $D$ for vertices with at least
two prime factors counted with multiplicity in $(257,L]$.
Our [previous exterior estimate](exterior.md) applied off $A_P\cup D$.
We now prove the following stronger support statement with a slightly
smaller credit.

**Exterior theorem.** Every cover has at least
$$
0.000057562506493\,N-o(N)
$$
members outside $A_L\cup D$. This is a computer-assisted consequence
of the exterior enumeration, independent of the history of the
Khanukov and Koch ranks.

## 1. Removing potentially overlapping rows

Use the notation and all exclusions in [the exterior proof](exterior.md).
Each retained row has vertices $ted\{pq,ps,qs\}$ with $s=hr$,
$h=2^ka\ge2$ and $r>P$ prime. The endpoints $p,q$ exceed $L$,
as do all prime factors of $d$. The multiplier $e$ is 1 or a single
prime in $(P,L]$, with $e=1$ required when $r\le L$.
The smooth labels $t,ht,ht$ satisfy $I(t)\ge6t$ and
$I(ht)\ge3ht$, where $I(x)$ is the least possible largest entry
of a reciprocal triple containing $x$. The height in a block is
$N$ divided by its common rough part, rounded down.
By the row window the three $P$-block heights are strictly below
$6t,3ht,3ht$, respectively.

On increasing the cutoff from $P$ to $L$, at most one extra prime
$\ell$ moves into a smooth label $x$. The new label is $\ell x$ and
the real height before rounding is multiplied by $\ell$.
Keep the row if every such prime satisfies
$$
\ell\ge 6ht-1.
$$
This suffices even at equality. Indeed a triple through the new height
containing $\ell x$ would have maximum strictly below
$3ht\ell\le\ell(\ell+1)/2$. Here $6t\le3ht$.
If all entries are divisible by $\ell$, divide by it and use the
original height bound for $x$. Otherwise, in the primitive form
$(uv,u(u+v),v(u+v))$, $u<v$, $(u,v)=1$, the prime must divide
$uv(u+v)$. Then $u+v\ge\ell$ and $v\ge(\ell+1)/2$, impossible.
This is the prime-removal argument of
[Khanukov v0.3](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex#L181-L224)
applied to the enlarged blocks. The restriction to vertices off $D$
continues to hold because we only discard rows.

## 2. Checking the loss without enumerating prime pairs again

For $r>L$ only $e$ can move. Retain the unit scale and truncate the
previous reciprocal sum over eligible primes $e$ at the lower end
$6ht-1$. For a progression this condition is constant on a whole path
at fixed multipliers. Thus the original alternating integral is multiplied
by the new label weight in place of its old weight.

For $r\le L$, the even vertices acquire $r$ and the odd vertex stays
unchanged. Let $c=1$ for sums and $c=3$ for differences. In both cases
$cs>2L$. For differences use $5p<3q$, hence $3(q-p)>2p$.
Consequently
$$
 r\ge\max(P+1,\lfloor 2L/(ch)\rfloor+1).
$$
Keep a whole bin for a label $t$ only when this lower bound reaches
$6ht-1$. This can discard some safe rows. All weights are nonnegative,
so the retained credit remains valid. No inclusion-exclusion estimate
for the discarded vertices is needed.

Run from the problem directory with Python 3.9 or later.

~~~sh
python3 code/exterior.py --tables
python3 code/overlap.py
~~~

[The checker](../code/overlap.py) uses the [stored bins](../code/exterior.tsv)
and [path integrals](../code/integrals.tsv). Their full regeneration is
described in [exterior.md](exterior.md#reproduction). In units of
$10^{-15}$ the progression, remaining mixed and remaining pure credits
round down separately to 18,476,184,186, 17,479,416,028 and
21,606,906,278. Summing before rounding gives 57,562,506,493.
The difference of the two directed certificates is at most
1,158,691,914 units. This bounds the reduction in guaranteed credit.
It is not a count of the actual vertices discarded.

## 3. A sufficient condition on iterations 14, 17 and 23

Let $A_{P,H}$ be the incident vertices in $P$-blocks of height at most
$H=17800000$. Retain the rank and arithmetic inputs of the
[frontier calculation](frontier.md#1-what-must-be-assumed).
In its outside-count hypothesis replace the counting region
$[1,N]\setminus A_{P,H}$ by
$$
 (A_L\cup D)\setminus A_{P,H}
$$
and allow a loss of $\lambda N$ on the right. Every $P$-internal
triple is $L$-internal. Consequently the entire frontier calculation
now charges $A_L\cup D$, which the new rows avoid. This gives
$$
 \limsup f(N)/N\le
 0.827549195312679-0.000057562506493+\lambda
 =0.827491632806186+\lambda.
$$
The target follows if $\lambda\le0.000004354616974$.
In particular, for any iteration that only uses internal triples
with primitive prime factors at most $L$, the loss to these new rows
is **zero**. Arbitrarily large common multipliers cause no problem.
The same is true of charges entirely in $D$. It suffices to bound the
remaining payments in the final accounting, counting each payment
only once after replacements.

The [iteration 23 profile used by the verifier](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/verify24.py#L39-L56)
is internal to $P$-blocks and therefore safe under its rank hypothesis.
This observation does not locate the rest of the iteration 23 coefficient.
[The replay report](https://github.com/khanukov/erdos302/pull/29)
identifies a scalar from iteration 14 and data from iteration 17
carried by iteration 19. The [archive manifest](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/inheritance.json)
pins archives 20–23. The [inheritance checker](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/verify_inheritance.py)
requires those archives separately. We found no public decomposition
that bounds the unlocated payments by the allowed loss. This is the
remaining obstruction to certifying the target.

## 4. A separate reconstruction without the outside-count hypothesis

To test the missing assumption, we also rebuild a bound from the
available ranks alone. This route uses neither the iteration 23 density
coefficient nor an assumption about the locations of its other payments.

**Inputs.** We assume the certified smooth-block profiles recorded in
[Khanukov v0.3](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex)
are valid, as are the two exterior credits $g_0,g_m$ and their
disjointness from $A_P$ and each other. Their vertices are in $D$.
We assume the stage thresholds in
[reference.xz](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/check/short_lift.cpp)
are valid lower ranks for their prime stages. The linked reader
specifies the format. We retain the finite rank assumptions from the
frontier note, including paid23, previous-thr, terminal and both Koch
tables. This computation checks how the inputs combine. It does not
verify the input witnesses.

**Recurrence.** Use Kitamura's smooth-block split, in the order
$3,2,5,7,\ldots,5003$. At stage $j$ through prime $p_j$, write
$S_j(h)$ for the integers through $h$ supported on those first $j$
primes. Any lower cover ranks $U$ can use the split
$$
 S_j(h)=S_{j-1}(h)\ \sqcup\ p_j S_j(\lfloor h/p_j\rfloor).
$$
Start with rank zero at height zero or stage zero. Through
$X=63000000$ recover the old rank from the sum of its two child ranks
plus the correction stored in mass.cells. In a separate array take
the maximum of the old rank, the number of positive-index reference
thresholds reached, the preceding merged height, and the sum of the
two merged child ranks. At the last stage ($p_j=5003$) also include the frontier rank
$Z(h)$ for $h\le H$. Its increases suffice because of monotonicity.
All these operations preserve lower bounds by induction. Above $X$
use the sum of the merged child ranks alone. The program overwrites
the preceding stage in ascending height, so the divisible child has
already been updated.

**Integral.** Let $d_j(h)$ be the merged rank minus its split sum.
This is nonnegative, vanishes above $X$, and is recomputed after
every maximum. Integrating a constant interval $[a,b)$ of value $v$
gives a contribution
$$
\prod_{i<j}(1-1/p_i)\cdot v(1/a-1/b).
$$
Indeed, let $F_j$ sum the rank at $\lfloor N/m\rfloor$ over $m\le N$
coprime to the first $j$ primes. Iterating the divisible child through
all powers of $p_j$ shows that $F_j-F_{j-1}$ sums $d_j$ over roots
coprime to the first $j-1$ primes. Count those roots periodically and
telescope from $F_0=0$. All resulting terminal omissions are on $A_P$
since restricting any cover to internal incident vertices suffices
for this calculation.

The program floors each interval mass in units of $10^{-24}$ before
multiplication by the exact prime product. To avoid a large intermediate
product it divides $10^{24}v$ by $ab$ and multiplies the quotient and
remainder separately by $b-a$. The remainder product is below
$(X+1)^3$ and the quotient product is at most $10^{24}X$ since
$b-a\le ab$. Each integral sum fits signed 128 bits since the
rank is at most the height and $\sum_{h\le X}1/(h+1)<20$.

The original exterior credit is rounded down to
$0.0001743788090915927106+0.0000069278581574980589$.
The new [exterior estimate](exterior.md) of 0.000058721198407
applies in full since $A_P\cup D$ contains every reconstructed charge.
We use this estimate once, with no further addition from section 2.

## 5. Replaying the reconstruction

Use the five pinned files and compiler instructions in
[the frontier note](frontier.md#4-replay). From the problem directory
the two additional files and the full replay are obtained as follows.

~~~sh
old=https://raw.githubusercontent.com/khanukov/erdos302/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae
new=https://raw.githubusercontent.com/khanukov/erdos302/e1fc08de7105d35fb434a67c708b32d666ef7566
curl -fLsS "$old/upper-0830783022367/checks/mass.cells.xz" -o inputs302/mass.cells.xz
curl -fLsS "$new/upper-v0.4/data/reference.xz" -o inputs302/reference.xz
c++ -O3 -std=c++17 code/rebuild.cpp -o /tmp/rebuild302
python3 code/rebuild.py /tmp/rebuild302 /tmp/frontier302 inputs302 inputs302/koch.zip inputs302/mass.cells.xz
~~~

[The rank sweep](../code/rebuild.cpp) processes 670 stages. The
[driver](../code/rebuild.py) checks file digests and compares the
regenerated rows with [the saved table](../code/rebuild.tsv).
For a short arithmetic check run `python3 code/rebuild.py --table`.
The three columns are the prime, old correction mass and merged
correction mass, before multiplying by the preceding prime product.

## 6. What the reconstruction recovers

The original and merged internal omission densities rounded down to
15 places are 0.169035670966572 and 0.171426507928410. Using the full
rational totals before rounding, section 4 gives
$$
 \limsup f(N)/N\le 0.828333464205933.
$$
This is conditional on the finite inputs and v0.3 exterior packing
listed in section 4. It does not import the iteration 14 scalar or
iteration 23 global coefficient. Compared with 0.827495987423160 the
reconstruction falls short by about 837.48 omissions per million.
That difference is a gap between estimates, not evidence that any
particular earlier charge overlaps an exterior row.
