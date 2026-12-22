# A fourth-moment threshold for monochromatic five-term progressions

David Rosa · Partial result on Erdős #1186 · 22 December 2026

This computer-assisted argument gives a restricted-difference theorem,
an exact optimum for two overlapping windows and a limit on the resulting
interval estimate. The asymptotic question for growing lengths and the
value of the interval constant at length five remain open.

## 1. Statements

Put

$$
\rho=\frac{584524269799505221916006978539831}
{183798996979894735230395123500872467}
=0.00318023645\ldots,
\qquad S=(1,2,3,4,5,2,4,6,8,10).
$$

All sums over the list $S$ count both copies of 2 and of 4.

**Restricted differences.** Given any 255 distinct integers in a set
$A$, every two-coloring of the integers has a monochromatic five-term
arithmetic progression of positive step $s|a-b|$ for some distinct
$a,b\in A$ and $s\in S$. The proof using only fourth-order matching
works for 315 integers. The improvement to 255 uses the entire overlap
distribution in §6.

Define $r_m=m$ for odd $m$ and $r_m=m-1$
for even $m$. For any $m=|A|\ge315$ and any
coloring of $[n]$, some such step has at least

$$
\frac{n(\rho-1/r_m)-180\operatorname{diam}(A)}{10}
$$

monochromatic progressions. Here the step can depend on the coloring
and on $n$. We count positive steps once.

**Exact scope of the threshold.** Consider two probability laws $L_0,L_1$
on words $z=(z_0,\ldots,z_{20})$ of signs. Each is stationary on its
window, meaning that its first and last 20 signs have identical joint laws.
Require the following two lists to agree in all moments of degree at most four,
meaning expectations of products of any subset of at most four coordinates.

$$
(z_0,z_2,\ldots,z_{20})\text{ under }L_0,\qquad
(z_0,z_1,\ldots,z_{10})\text{ under }L_1.
$$

These lists describe the overlap between steps $d$ and $2d$.
Write $C_t(h)=\mathbb E_{L_t} z_0z_h$ and

$$
M(z)=\sum_{j=1}^5 {\bf1}\{z_0=z_j=z_{2j}=z_{3j}=z_{4j}\}.
$$

Among such pairs of laws with $M=0$ almost surely under both, we have

$$
\boxed{\max_{L_0,L_1}\min_{t=0,1\,;\ 1\le h\le20} C_t(h)=-\rho.} \tag{1}
$$

Stationarity gives the same avoidance at every translate fitting the
window. If only moments through degree three have to agree across the
overlap, all 40 correlations can be zero with the same avoidance.
Thus fourth moments change the answer to the feasibility question with
nonnegative correlations. Stationarity within each window uses its full
joint law.

Averaging over distinct ordered pairs from $A$ gives lower bounds
$C_t(h)\ge-1/r_m$ in the cyclic model below. Since
$314\rho<1<315\rho$, the least integer $m\ge2$ for which those bounds,
stationarity and the indicated matching force a hit is 315.
The sharpness concerns these conditions alone. The laws exhibiting
sharpness need not come from one coloring and one set $A$.

## 2. A certificate on all words

All data are relative to the problem directory. The first three rows of
`code/five/scores.txt` give two integers $b_0,b_1$ and two lists
$p_1,\ldots,p_{20}$ and $q_1,\ldots,q_{20}$, respectively. All other
rows are quadruples $(i,j,h,w)$ with $0<i<j<h\le10$. Set

$$
Q_r(z)=\sum_{(i,j,h,w)}wz_0z_{rh}
(z_{ri}z_{rj}+z_{r(h-j)}z_{r(h-i)}).
$$

Both summands count even when equal. Define

$$
T_0=\sum_h p_h z_0z_h+Q_2,\qquad
T_1=\sum_h q_h z_0z_h-Q_1.
$$

Combine $p_h$ at index $h$ and $q_h$ at index $2h$, adding contributions
at coincident indices. The resulting coefficients $a_1,\ldots,a_{40}$
are all nonnegative, though some original entries are negative.
Write $B=\sum a_h>0$. Directly, $b_0+b_1=-\rho B$.

**Finite lemma.** There exist functions $V_t$ on 20 signs such that
for every word of length 21 and $t=0,1$,

$$
16(T_t(z)-B M(z)-b_t)\le
V_t(z_0,\ldots,z_{19})-V_t(z_1,\ldots,z_{20}). \tag{2}
$$

Here is the complete computational procedure. Run from the repository root

```sh
python3 problems/1186/code/overlap.py
```

It uses Python integers and rational numbers with no external packages.
For (2), encode sign $z_i$ as $(-1)^{\mathrm{bit}_i}$ with bit zero
least significant. Identify each state of 20 signs with its simultaneous
negative, taking the smaller binary integer. Every score is invariant
under negation, so it suffices to check words with bit 20 zero. With
$N=2^{20}$, the word $0\le u<N$ is an edge from $u\mathbin{\mathrm{div}}2$
to $\min(u,N-1-u)$. The source is the canonical suffix
$(z_1,\ldots,z_{20})$ and the target the canonical prefix
$(z_0,\ldots,z_{19})$.

To evaluate the left side, expand 16 times the monochromatic indicator
on five signs as the sum of all even subset products, by expanding
$\prod(1+z_i)+\prod(1-z_i)$ and dividing by two. Store each coefficient
at its subset mask after deleting bit 20, whose sign is positive.
For each of the 20 bits, replace paired entries $(x,y)$ without and
with that bit by $(x+y,x-y)$. Each pass evaluates the variable at
$+1,-1$, so the resulting array is exactly the edge costs.

Initialize all potentials at zero. For an edge from $v$ to $v'$ with
cost $e$, raise $V_t(v')$ to $V_t(v)+e$ when larger. The program can
skip sources unchanged since the previous pass. After constructing the
arrays it checks **every** edge inequality directly. No assumption on
the convergence of this search is needed. The two maxima obtained were

```text
236816518939584940501761864854170886656
145878688742227391059954295016029417152
```

This proves the finite lemma by exhaustion.

Take expectations in (2) and sum. Stationarity removes the potentials,
fourth moments cancel the two $Q$ terms and pair matching combines the
coefficients. Denote the common lag values by $c_h$, using $C_0(h)$
for $1\le h\le20$ and $C_1(j)$ for $h=2j$ with $1\le j\le20$.
Omit unused indices. We obtain

$$
\mathbb E_{L_0}M+\mathbb E_{L_1}M
\ \ge\ \rho+\sum_{h:a_h>0}\frac{a_h}{B}c_h
\ \ge\ \rho+\min_{t,h} C_t(h). \tag{3}
$$

This proves the upper bound in (1).

## 3. Exact witnesses

Each row of `code/five/optimal.txt` gives a level, a positive integer
weight and a binary period, read as signs as above. Independently for
each law, choose a row at its level with probability proportional to
weight times period length. Read 21 signs cyclically starting at a
uniform position in a uniform direction and multiply all by an independent
fair sign. These laws are stationary and have zero odd moments.

The same program checks every cyclic start at steps 1 through 5 in
every period for avoidance. Reversing direction preserves this property.
It evaluates an even moment on offsets $H$ by the formula

$$
\frac{\sum_{(w,z)}w\sum_{x\bmod |z|}\sum_{e=\pm1}
\prod_{h\in H}z_{x+eh}}{2\sum_{(w,z)}w|z|}.
$$

The 51 and 48 rows give equality on the two lists for all pairs and
quadruples. Translation reduces these checks to subsets containing zero.
Their least pair correlation over both windows is exactly $-\rho$.
This proves attainability in (1).

For the degree-three comparison take the same law at both levels from
the 21 rows of `code/five/pairs.txt`, which omit the level field.
The program verifies avoidance and zero pair correlations at every
lag 1 through 20. The fair sign takes care of all odd products.
This comparison includes steps 3 and 5 within the windows, beyond
the earlier obstruction for powers of two.

## 4. From moments to colorings

For a coloring $f$ of the cyclic group of order $n$, take $x$ uniform
and use $z_i=f(x-2^t i d)$ at level $t$. The step $d$ may be random,
independent of $x$. These laws are stationary and agree on the entire
overlap. Write $F(u)$ for the number of cyclic monochromatic five-term
progressions of step $u$ counted by endpoint, allowing repeated points,
and $R(u)=\sum_x f(x)f(x-u)$. For fixed $d$, (3) gives

$$
\sum_{s\in S}F(sd)\ge n\rho+\sum_h (a_h/B) R(hd). \tag{4}
$$

Take $d=a-b$ averaged over ordered distinct elements of $A$.
For each $h$, the sum of $R(h(a-b))$ over all ordered pairs including
the diagonal equals $\sum_x(\sum_{a\in A} f(x-ha))^2$. This is
nonnegative for even $m$ and at least $n$ for odd $m$, since each
inner sum is then odd. Subtract $mn$ for the diagonal and divide by
$m(m-1)$ to get an average of at least $-n/r_m$.
Also $F(-u)=F(u)$ by reversal. Thus some positive difference gives
a left side at least $n(\rho-1/r_m)$.

Periodize a coloring of $[n]$. Replacing cyclic counts by interval
counts loses at most $4sd$ endpoints per summand for $d>0$, even if
$4sd\ge n$. Since $\sum_{s\in S}s=45$, the total loss is at most
$180\operatorname{diam}(A)$. This proves the first assertion by
averaging the ten summands when $m\ge315$. Taking $n$ sufficiently
large works on any infinite coloring.

## 5. What this yields on unrestricted intervals

Let $\delta_5=\liminf_{n\to\infty} A(n;5)/n^2$, with $A(n;5)$
the minimum over two-colorings of $[n]$. Multiply (4) by $1-d/D$
and sum over $1\le d<D$. The same square argument with $A=[D]$
gives a weighted correlation sum at least $-n/2$ at each lag.
The weights sum to $(D-1)/2$ and the weighted sum of $d$ is
$(D^2-1)/6$. Each interval progression is counted with weight at
most ten. Thus for a minimizing coloring,

$$
10 A(n;5)\ge \tfrac n2(\rho(D-1)-1)-30(D^2-1).
$$

Taking $D/n\to\rho/120$ yields $\delta_5\ge\rho^2/4800$,
about $2.11\cdot10^{-9}$. This estimate is weak. For example,
the known [two-color forcing length 178](https://www.sciencedirect.com/science/article/pii/0012365X79900906)
and the elementary host count in §6 of `proofs/bound.md` already give

$$
\delta_5\ge\frac{1}{2\cdot177\cdot174}
\prod_{p\le44\text{ prime}}(1-1/p)>2.30\cdot10^{-6}.
$$

**A limit even with reweighting.** Consider any nonnegative weighting
of the ten tests, normalized to sum to one. Suppose one deduces a
lower bound $c$ on their combined expected value from stationarity,
the stated matching and nonnegative correlations alone. Mix each law
of §3 attaining (1) with the same constant-word law in proportion
$\theta=\rho/(1+\rho)$, retaining the old law with probability
$1-\theta$. All correlations become nonnegative, matching persists
and every test has expectation $\theta$. Hence $c\le\theta$.

More explicitly, consider the transfer which averages steps with the
triangular weights above, uses a uniform asymptotic guarantee $c-o(1)$
from those local conditions, subtracts the full $4sd$ per summand
and bounds multiplicities by the sum of the weights. The averaged
correlations are at least $-1/(D-1)$, so even requiring exact
nonnegativity for the limiting laws cannot evade this example.
With $D/n\to\lambda$ and weighted mean multiplier $\bar s\ge1$,
the best bound from that calculation is at most

$$
\max_{\lambda\ge0}
\left(\frac{\theta\lambda}{2}-\frac{2\bar s\lambda^2}{3}\right)
=\frac{3\theta^2}{32\bar s}\le\frac{3\theta^2}{32}
<9.43\cdot10^{-7}.
$$

Consequently that transfer cannot reach even the elementary host
estimate. This ceiling is specific to the stated relaxation and
boundary and multiplicity estimates. It leaves open stronger matching,
more scales and arguments retaining the dependence on the endpoint.

## 6. Stronger consistency on the intersection

For the additional exact certificates run

```sh
python3 -B problems/1186/code/more_overlap.py
```

All files below are in `code/five/`. They use the same period convention
and the same calculation of edge costs. To allow higher degrees, a row
of coefficients after the first three rows lists the nonzero elements of
a set $U\subseteq\{0,\ldots,10\}$ containing zero, followed by its
weight $w$. With $h=\max U$, its contribution to $Q_r$ is

$$
w\left(\prod_{i\in U}z_{ri}+\prod_{i\in U}z_{r(h-i)}\right).
$$

The verifier requires even cardinality, so negation remains a symmetry.

**Two extra moments.** In addition to degree four, require agreement of
the products on $H=\{0,1,2,3,5,6\}$ and $6-H$ on the two lists in §1.
Then the optimum in (1) is exactly $-\sigma$, where

$$
\sigma=\frac{4210123172302733154548358086153027}
{1322705319496516810905327338439498961}.
$$

Indeed, `six-scores.txt` uses quartics and the reflected pair of products
just specified. The verifier checks the same nonnegativity and all of
(2) with $-(b_0+b_1)/B=\sigma$. Thus (3) holds with $\sigma$.
The 52 and 48 periods of `six.txt` pass the avoidance, matching and
minimum-correlation checks with minimum $-\sigma$. Both inequalities
are strict in $\rho<\sigma<1/314$. The integer threshold remains 315.

**Full overlap.** Require the two 11-coordinate lists to have exactly
the same distribution. Under this condition the optimum in (1) is
$-\tau$, where

$$
\tau=\frac{410380065902569059821}{104540537874049514538939}
=0.00392555915\ldots.
$$

For the upper bound, use `full-scores.txt`. The higher degree terms all
cancel since we now match every product on the overlap. For this file
the verifier uses $10B M$ in place of $B M$ in (2), and checks
$-(b_0+b_1)/B=\tau$. We get

$$
10(\mathbb E_{L_0}M+\mathbb E_{L_1}M)
\ge \tau+\sum_{h:a_h>0}(a_h/B)c_h.
$$

For attainability, use the 55 and 54 periods in `full.txt`. The program
checks avoidance and minimum correlation $-\tau$. To check matching, it
records a histogram over all 2,048 words for each list. For every period,
origin and direction it credits the period weight to the observed word
and its simultaneous negative. The two histograms agree exactly after
normalization. In particular these two laws can be coupled to agree
pointwise on the intersection by sampling the common list and then
sampling conditionally at both levels.

Since $254\tau<1<255\tau$, the exact threshold for these strengthened
conditions and the parity-adjusted pair bounds is 255. In the actual
cyclic construction the two lists coincide pointwise. Repeating §4
with the factor ten on the left gives, for some permitted positive step,
at least

$$
\frac{n(\tau-1/r_m)-1800\operatorname{diam}(A)}{100}
$$

monochromatic progressions in $[n]$. This proves the claimed result
for $m\ge255$. Sharpness for actual colorings does not follow.

Finally mix the fully matching witnesses with constant words as in §5,
using proportion $\tau/(1+\tau)$. Even with the entire overlap matched,
the same interval calculation with arbitrary nonnegative test weights
can yield at most

$$
\frac{3}{32}\left(\frac{\tau}{1+\tau}\right)^2
<1.44\cdot10^{-6}.
$$

This still falls below the elementary bound from 178. The obstruction
survives imposing all moments on this one intersection.
