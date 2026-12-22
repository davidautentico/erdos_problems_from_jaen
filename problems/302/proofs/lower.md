# A simultaneous lower construction for Erdős 302

David Rosa · 22 December 2026

Research note developed with OpenAI Codex (GPT-6). Preliminary.
No human verification claimed. Logarithms are natural unless indicated.

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $a,b,c$ satisfying $1/a=1/b+1/c$.

**Theorem.** For all sufficiently large $N$,
$$
 f(N)\ge (5/8+e^{-614})N.
$$

Cambie's construction gives $5/8$. [Khanukov](https://github.com/khanukov/erdos302)
obtained a strict increase by applying an odd-quarter padding argument
to Della Pietra's structured construction for problem 301. The
[explicit overlay](https://github.com/khanukov/erdos302/blob/main/lower-lean/explicit-overlay/README.md)
gives $1/(86400\,\mathrm{commonL})$ above $5/8$. The
[definition](https://github.com/khanukov/erdos302/blob/main/lower-lean/explicit-overlay/fixed-mixed-composition/CommonL.lean)
has $\mathrm{commonL}\ge2^{2S^{10000}}$ for $S\ge2$, so our
increment is larger than that particular explicit guarantee. We do
not compare with the size of the unspecified qualitative gain.

We use rough integers and a weighted sieve. Two simultaneous prime-factor
tests protect a thin added set and the old vertices at different costs.
We use the known passage from bounded primitive parameters to the full
problem, but do not use the prior strict lower bound in the argument.

## 1. Why overlapping paths matter

In the [prime-path construction](prime-paths.md), consider adding a
second copy at twice the dilation. For primes $p,w,q,r$ with
$2w=p+q$, $r=2q-p$, the triples
$$
 (pq\cdot2,4pw,4qw),\qquad (pr,2pq,2qr)
$$
share $2pq$. For example take
$(160019,160169,160319,160619)$ and $N=5pq$.
Both triples lie in the range and the shared omission covers both.
Even the smooth parts $1,2,4$ are isolated in their respective blocks
here since $I(1)=\infty$, $I(2)=6$, $I(4)=12$ in the notation of
that note. Thus one cannot sum separate single-row cover costs.
For a lower bound we instead remove exceptional vertices globally
and count all remaining conflicts together.

## 2. Starting set and order of limits

Write $P(z)=\prod_{p\le z}(1-1/p)^{-1}$. We use
$\log z\le P(z)\le e^6\log z$ and
$\sum_{p\le z}\log p/(p-1)\le 6\log z$ for $z\ge2$, as proved in
[rate.md](rate.md). Set
$$
 Z=\exp(\exp(600)),\qquad L=\log P(Z),\qquad 600\le L\le606.
$$
Start with the odd numbers through $N/4$ and all integers in $(N/2,N]$.
Adjoin
$$
 E=\{b=2m:N/5<b\le N/4,\ p\nmid m\text{ for every prime }p\le Z\}.
$$
By periodicity $|E|/N\to e^{-L}/40$.

Call the ordered entries $a<b<c$. The original set is admissible.
An odd smallest entry forces both other entries even by
$(b-a)(c-a)=a^2$, and two entries above $N/2$ give $a>N/4$.
An entry above $N/2$ cannot be smallest. An added entry cannot be
smallest either. If $b\le N/4$ then $a=bc/(b+c)\le N/5$ since $c\le N$, and otherwise
$a>N/4$. Thus $a$ is odd and $b$ must be added, since two upper
entries are impossible. This includes the case where $c$ is added too.

Write each triple uniquely as $d(uv,u(u+v),v(u+v))$, with
$u<v$ coprime, by reducing $b/c=u/v$. Then $d,u,v$ are odd and
$d,u,(u+v)/2$ have no prime factors through $Z$. Since $(u+v)/2>1$,
we have $v>Z$.

Fix any integer cutoff $R>Z$ on $v$, and take $N\to\infty$ first.
All prime tests below then involve finitely many primes. We use
$\lim_{R\to\infty}\lim_{N\to\infty} f_R(N)/N=\lim f(N)/N$,
where $f_R$ forbids triples with $v\le R$. See
[Khanukov's truncation theorem](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density)
or [rate.md](rate.md). This order avoids requiring uniform distribution
of residues for a moving cutoff.

## 3. Simultaneous tests

For a dyadic scale $J=2^j\le v<2J$ put
$$
 Y=J^{1/192},\quad h=\max(0,\log P(Y)-L),\quad
 \Omega(n)=\sum_{Z<p\le Y}\nu_p(n).
$$
Here $\nu_p$ is the exponent of $p$ in $n$. We always have
$j\ge\lfloor\log_2 Z\rfloor$. For $D=1.006$ or $1.37$ set
$$
 M_D(Y)=\prod_{Z<p\le Y}\frac{1-1/p}{1-D/p},\qquad
 \log M_D(Y)\le (D-1)h+10/Z.
$$
The inequality follows by expanding the logarithm, since the terms
of degree at least two at each prime total at most $4/p^2$.

Remove the following vertices if the indicated test succeeds at
**any** relevant scale through $R$.

* From $E$ remove $n$ if $1.006^{\Omega(n)}/M_{1.006}(Y)>21/20$.
* From the entire set remove $n$ if
  $1.37^{\Omega(n)}/M_{1.37}(Y)>e^{L+10}$.

In limiting natural density, prime exponents on a finite list are
independent with $\Pr(\nu_p\ge i)=p^{-i}$ by the Chinese remainder
theorem. The same holds for primes above $Z$ conditional on membership
in $E$, by counting $m$ in its interval. One can first cap exponents
and then let the caps grow, since the discarded probability is bounded
by a finite sum of geometric tails. Consequently the normalized products
in the tests are nonnegative martingales of mean one as primes are
exposed. The probability of ever exceeding $T$ is at most $1/T$.
Indeed partition by the first crossing and use that the remaining
independent factors have mean one. Thus the first test leaves at least
$e^{-L}/840$ in added density and the second costs at most $e^{-L-10}$
of the ambient density, irrespective of how often the paths overlap.

## 4. Counting the surviving conflicts

Put
$$
 x=1.006^{-150},\qquad y=1.37^{-0.46},\qquad
 A=4-2xy-y^2-xy^2.
$$
For each triple use the weight
$$
 W=x^{\Omega(b)}y^{\Omega(a)+\Omega(c)}
 =(xy^2)^{\Omega(d)}(xy)^{\Omega(u)+\Omega(u+v)}
 (y^2)^{\Omega(v)}.
$$
If the triple survives, the tests imply
$$
 W^{-1}\le \exp(17+0.92L+(0.9+0.92\cdot0.37)h).
$$
Indeed $150\log(21/20)+0.92\cdot10+1510/Z<17$.
For $Y\le Z$ the weight is exactly one. Crucially
$$
 A-0.9-0.92\cdot0.37>1.0004.
$$
This follows by rational upper bounds $x<0.407665$ and
$y<0.865185$, checkable by raising to powers 150 and 50 respectively.

For this scale, enlarge to $1\le u,v\le2J$ and
$1\le d\le N/J^2$. Keep the restriction on $d$ through $Z$ and,
for $u,u+v$, the prohibition of odd prime divisors through $\min(Y,Z)$.
Dropping the other restrictions only increases the sum of weights.
The limiting mean of the $d$ factor with its restriction is at most
$$
 e^{-L}\exp(-(1-xy^2)h+10/Z).
$$
Indeed the medium-prime factor is $(1-1/p)/(1-xy^2/p)$,
whose logarithm is at most $-(1-xy^2)/p$. The sum of the reciprocal
medium primes differs from $h$ by at most $2/Z$.

The sieve in section 5 bounds the mean of the restricted $u,v$ factor by
$$
 12 P(\min(Y,Z))^{-2}
 \exp(-(3-2xy-y^2)h+10/Z).
$$
The box volume is at most $4N$. Thus for $Y>Z$ the limiting upper
density of surviving triples at this scale is bounded by
$$
 e^{21}e^{-2.08L}e^{-1.0004h},
$$
using $48e^{17+20/Z}<e^{21}$. For $Y\le Z$ use instead
$48e^{-L}P(Y)^{-2}$, with no medium factors.

## 5. The two-variable sieve

Independently at each odd prime through $\min(Y,Z)$ reject if it
divides $u$ or $u+v$. For $Z<p\le Y$ activate the three divisibility
tests on $u,u+v,v$ independently with probabilities $1-xy,1-xy,1-y^2$
respectively. Rejection means at least one activated test divides its
argument. For fixed $u,v$ the avoidance probability dominates the
restricted weight since repetitions only decrease the weight.

In the uniform residue model, independent across primes, write $g_p$
for the rejection probability. At small odd primes $1-g_p=(1-1/p)^2$.
At medium primes, three lines meeting only at the origin give
$g_p\ge (3-2xy-y^2)(p-1)/p^2$. Hence
$$
 V=\prod(1-g_p)\le 4P(\min(Y,Z))^{-2}
 \exp(-(3-2xy-y^2)h+10/Z).
$$
Here $\sum_{p>Z}p^{-2}\le 2/Z$ and
$h-\sum_{Z<p\le Y}1/p\le 2/Z$. More precisely the sum of these
two errors is at most $2/\lfloor Z\rfloor$ by comparison with
$2\sum_{n>\lfloor Z\rfloor}1/(n(n-1))$, which suffices for $10/Z$.

We prove actual box avoidance is at most $3V$. Let $I_p$ be the
rejection indicator and $D_0=J^{1/7}$. Form
$$
 T=\sum_{d\le D_0}\prod_{p\mid d}\frac{g_p-I_p}{1-g_p},
 \qquad G=\sum_{d\le D_0}\prod_{p\mid d}\frac{g_p}{1-g_p},
$$
summing only squarefree products of the tested primes, including 1.
On avoidance $T=G$. In the independent model $\mathbb E T^2=G$
by orthogonality. The unrestricted sum for $G$ is $1/V$.
After normalization it is the distribution of a product of primes
included independently with probabilities $g_p$. Its expected logarithm
is at most $3\sum_{p\le Y}\log p/p\le18\log Y$ by section 2.
Markov gives $G\ge(1-126/192)/V$. To get the desired constant 3,
note that $1-126/192=11/32>1/3$.

In the actual box each pair of summands depends on residues modulo
at most $D_0^2$. Each individual summand has magnitude at most $D_0$,
since $g_p/(1-g_p)\le 2$ for the odd primes in use. The two uniform
coordinates modulo this modulus differ from ideal residues in total
variation by at most $D_0^2/J$ by incomplete periods. Activation
uses the same law. Summing the resulting errors over all pairs gives
$\mathbb E T^2\le G+2D_0^6/J=G+2J^{-1/7}$.
Since $G\ge1$ and $J>Z/2$, the avoidance probability is at most
$(1+2J^{-1/7})/G\le3V$. This proves the claimed estimate.

## 6. Summation

For $Y\le Z$, $P(Y)\ge j/300$. Summing $48e^{-L}(300/j)^2$
over $j\ge\lfloor\log_2 Z\rfloor$ gives less than $e^{-L-30}$.
For $Y>Z$ put $M=300e^L$. Then
$e^{-1.0004h}\le\min(1,(M/j)^{1.0004})$. Its sum over positive
integers is at most $2501M$ by integral comparison. Since $21+\log(2501\cdot300)<35$, the resulting density is at most $e^{35-1.08L}\le e^{-L-13}$.
Remove one vertex from each surviving triple. Even if the same
vertex is requested repeatedly this costs at most the sum of counts.
For each fixed $R$ the limiting lower bound is therefore at least
$$
 5/8+e^{-L}(1/840-e^{-10}-e^{-30}-e^{-13})
 >5/8+e^{-L}/1000.
$$
The bound is uniform in $R$ after the limit in $N$. Passing to the full
density and using $L\le606$ gives a gain at least $e^{-606}/1000>e^{-614}$,
so the stated weaker gain holds eventually. The computation of the
optimal value remains open.

## 7. Exact two-layer boundary calculation

For completeness the interaction in section 1 can be optimized exactly
for any subfamily of the two layers. Use the same odd labels $t$,
rough multipliers $k$ and prime ranges as in [prime-paths.md](prime-paths.md).
Each base progression $p,p+g,p+2g$ contributes rows at dilations
$2^jkt$, $j=0,1$. Allow arbitrary missing rows. For each vertex,
recover $k$ by removing prime factors through the top of the range,
$t$ from the odd small-prime part, and the two progression primes
from the large-prime range. Let $i$ be the exponent of two and $x$
the lesser progression prime. The product of $2^i$ and the difference
of the two progression primes is the same $D=2^{j+1}g$ throughout
a row. Thus shared vertices require identical $k,t,D$.

At fixed $k,t,D$ the pair $(i,x)$ identifies the vertex. A row is
$$
 \{(j,p),(j+1,p),(j+1,p+g)\}.
$$
Work separately in each residue class of $p$ modulo $D/4$, which
is integral since prime gaps here are even. In units of $D/4$, the last
vertex lies two columns ahead in layer zero and one ahead in layer one.
Sweep by increasing column, processing all rows starting there together.
Retain only the already purchased future vertices. After a column there
are at most two possible pending positions at level 1 and one at level 2.
Hence at most eight states suffice. For each state buy any subset of the
current rows' vertices that completes their cover, paying only for new
purchases. Drop past and current columns and minimize for each resulting
state. No later row uses a discarded column. Induction proves optimality
because any purchase can be delayed until a row first needs it. This
gives matching cover and independence sizes for the selected subfamily
only. The lower bound in sections 2–6 applies to the full problem and
does not depend on this calculation.

[lower.py](../code/lower.py) checks the critical rational inequalities,
the overlap example, all 256 subfamilies on four starting columns, and
the roles of added vertices in small-cutoff experiments. The finite
examples do not approximate the limiting martingale estimates.
