# Connected components and the cost of truncating Erdős 302

David Rosa · 21 December 2026

Research note developed with OpenAI Codex (GPT-6). No human verification claimed.

Write $H_R(N)$ for the hypergraph on $[1,N]$ whose edges are all dilates of
$$
 e(u,v)=(uv,u(u+v),v(u+v)),\qquad 1\le u<v\le R,\quad (u,v)=1.
$$
This parameterization of distinct reciprocal triples follows by reducing
the ratio of the two larger denominators. Use ordinary connectivity by
chains of intersecting edges. Let $f_R(N)$ be the independence number,
$\alpha_R$ its limiting density, and $\alpha$ the full limiting density.
We use $\alpha_R\downarrow\alpha$ from
[Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density)
or the [earlier note](rate.md). The smooth blocks there are unions of
components. We give a positive series for the deficit, prove a lower
bound on its tail and show why keeping only small components fails.

## 1. An expansion with rational component weights

For fixed $R$, list finite sets $C$ of positive integers with gcd 1
connected by the induced edges at cutoff $R$. Include $\{1\}$.
Let $m=\max C$. The following rule produces a rational weight $w_R(C)$.

For each $x\in C$, each primitive edge $e$ and each entry $b$ of $e$,
form $F=(x/b)e$. If $F\subseteq C$, skip it. Otherwise record
$(h,t)=(b/\gcd(b,x),\max F)$ in a list $L$. Define
$$
 w_R(C)=\sum_{J\subseteq L}
 \frac{(-1)^{|J|}}{\operatorname{lcm}_{j\in J}h_j\,
 \max(\{m\}\cup\{t_j:j\in J\})},
$$
using empty lcm 1 and subsets of list indices.

Indeed $dC$ is an entire component precisely when $dm\le N$ and
none of the events $h\mid d,\ dt\le N$ occurs. The entries of $e$
have gcd 1, so a rational multiple is integral exactly for an integer
multiplier. This also proves that the internal induced graph scales
unchanged. Inclusion-exclusion and division by $N$ give the claimed
limiting count per vertex. Every component has a unique such normalization.

For each $K$ the list with $|C|\le K$ is finite and enumerable. Divide
by the least element, start with 1 and successively adjoin all entries
of a scaled edge meeting the current set, requiring strict growth and
minimum 1. Clear denominators and normalize at the end, removing duplicates.
Every connected pattern is reached by this process.

In fact $\sum_C |C|w_R(C)=1$. To check tightness, write a vertex as
$st$ with $s$ supported on primes up to $2R$ and $t$ coprime to them.
The whole component has the same $t$. If it has more than $K$ vertices
then $N/t>K$, since the smooth factors are distinct. Either the vertex
is at most $N/\sqrt K$ or $s>\sqrt K$. For a uniform vertex the mean
of $\log s$ is at most $\sum_{p\le2R}\log p/(p-1)$ by counting prime
powers. Hence for $K>1$ the omitted mass is at most
$$
 K^{-1/2}+\frac{2}{\log K}\sum_{p\le2R}\frac{\log p}{p-1}.
$$
The exact omitted mass is also available by subtracting the finite sum
from 1.

Let $E_j(C)$ be the induced edges for cutoff $j$. Set
$$
 P_j(C;z)=\sum_{F\subseteq E_j(C)}(-1)^{|F|}
 z^{|\bigcup F|}(1+z)^{|C|-|\bigcup F|}.
$$
By inclusion-exclusion this counts independent sets by size. Then
$$
 1-\alpha=\sum_{R=2}^\infty\sum_C
 w_R(C)\big(\deg P_{R-1}(C;z)-\deg P_R(C;z)\big).
$$
Indeed, compare both cutoffs on the components at the larger cutoff.
Both independence numbers add over this partition. The difference on
each component lies between zero and its size, so tightness justifies
passing to the limit. The inner sum equals $\alpha_{R-1}-\alpha_R$,
and $\alpha_1=1$. All terms are nonnegative. Stopping at $R=2^r$
costs at most $e^{230}r^{-0.0069}$ by the earlier note, in addition
to the sum of omitted component masses at retained levels. This expansion
still requires finite independence computations and the bounds are costly.

## 2. A lower bound on the truncation error

For all sufficiently large integers $R$,
$$
 \alpha_R-\alpha_{R^2}\gg (\log R)^{-3}.
$$
In particular every fixed cutoff strictly overestimates the full density.

Take dyadic $X$ with $2R<X\le R^2/2$. Choose primes
$$
 X\le u\le1.1X,\quad 1.6X\le v\le1.7X,\qquad
 w=(u+v)/2\text{ prime}.
$$
There are $\gg X^2/(\log X)^3$ choices by the unconditional
three-term progression case of [Green and Tao, Linear equations in primes](https://arxiv.org/abs/math/0606088).
Indeed the forms $u,u+h,u+2h$ in $(u,h)$ are pairwise nonproportional
on a fixed dilated convex region of positive area. The choice $(1,0)$
avoids zero modulo every prime, and the local factors are $1+O(p^{-2})$
for odd primes by counting three distinct lines through the origin.

For each choice put $c=2vw$ and take
$2N/(3c)<d\le N/c$ with no prime factor at most $R^2$.
The resulting edge is $d(uv,2uw,2vw)$. Its three vertices are isolated
in $H_R(N)$. Their smooth parts through $2R$ are $1,2,2$.
The only possible primitive entry dividing 2 is 2 in $(2,3,6)$,
requiring the vertex to be at most $N/3$. Both even vertices exceed
that threshold since $u/v>1/2$.

All these edges are disjoint. The part supported on primes through
$R^2$ recovers the displayed primitive entry and the remaining part
recovers $d$. The two odd prime factors identify the dyadic scale,
their positions in the three disjoint intervals for $u,w,v$, and hence
the missing prime by the progression relation. Every selected edge is
present at cutoff $R^2$. Thus the loss in independence number is at
least the number of these edges, since all their vertices were isolated.

For fixed $R$ and $N\to\infty$, the count of allowed dilations divided
by $N$ tends to $\prod_{p\le R^2}(1-1/p)/(3c)$ by periodicity.
The product is $\gg1/\log R$ by the elementary product estimate in
[rate.md](rate.md). Since $c\ll X^2$, each scale contributes
$\gg (\log R)^{-4}$ and there are $\gg\log R$ scales. Monotonicity
extends strictness to smaller cutoffs. The same proof applies to any
truncation retaining only primitive triples with all prime factors
at most $2R$, compared with the full graph.

## 3. Escape from bounded components

For each fixed $K$, the proportion of vertices in components of size
at most $K$ tends to zero as $N\to\infty$ in the full graph. The same
holds along any $R=R(N)\to\infty$. Thus at fixed $K$ the finite
component mass from section 1 tends to zero as $R\to\infty$.

Use the [Maier–Tenenbaum close divisors theorem](https://dms.umontreal.ca/~koukoulo/documents/slides/Divisors-NTWS.pdf)
that almost all integers have divisors $a<b<2a$. For each fixed $P$
the same holds with both divisors free of primes through $P$.
Indeed write $n=st$ as in section 1 with threshold $P$. For bounded
$s$ the exceptional $t$ contribute $o(N)$ by the theorem. The tail
is bounded by $N\sum_{s>M}1/s$ over $P$-smooth $s$, which is arbitrarily
small relative to $N$ by convergence of the finite Euler product.

Reduce $b/a=w/v$ and put $u=w-v$. Then $1\le u<v$, $v,w$ are
coprime divisors of $n$ and $n$ is the largest entry of a triple
with middle entry $nu/v$. For any $\epsilon>0$ we can restrict to
$v\le B(P,\epsilon)$ while keeping lower density at least
$1-\epsilon$. To justify this step, the unrestricted density-one
statement alone need not suffice. Instead, for each fixed $P$ use
the following finite-window argument.

Give integer $n$ probability $n^{-s}/\zeta(s)$ for real $s>1$.
Any set of natural density one has probability tending to one as
$s\downarrow1$, by partial summation (bound the exceptional counting
function by $\delta x$ above a fixed threshold and use
$\zeta(s)\ge1/(s-1)$). Choose $s$ with success probability above
$1-\epsilon$, then a finite $B$ with the same strict inequality by
continuity from below. For this finite event, divisibility by at least
one eligible $vw$ with $v\le B$, natural density is at least the
probability just obtained. Indeed the prime exponents are independent
with tails $p^{-ks}$ under this law, compared with $p^{-k}$ in natural
density by the Chinese remainder theorem. The event is increasing in
these finitely many exponents, so coordinatewise coupling proves the claim.

Start with $P=2$ and repeat $K$ times, each time replacing $P$ by
$2B$ (choose $B>P$). The union bound gives lower density at least
$1-K\epsilon$ for simultaneous success. The reduced fractions $u/v$
are distinct since their denominators belong to disjoint intervals
$(P,B]$. Thus each successful vertex has at least $K$ distinct neighbors
below it, already at the last fixed cutoff. Let $\epsilon$ decrease
to zero. This argument proves no assertion about a single giant component.

The two obstructions address different limits. Arbitrarily large
components carry almost all vertices, while the improvement from adding
new triples can still tend to zero. Neither fact determines the optimum
inside those large components.
