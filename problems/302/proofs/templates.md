# A loss bound from primitive heights for Erdős 302

David Rosa · 22 December 2026 · Research note developed with OpenAI Codex (GPT-6)

A cover meets each triple of distinct integers $x<y<z$ through $N$
satisfying $1/x=1/y+1/z$. Its minimum size is $N-f(N)$.
Divide a triple by its gcd to obtain its **primitive shape**.
Write $c$ for the largest entry of that shape. All positive multiples
of the same shape count as one shape.

**Result independent of the inherited ledger.** Every cover must spend
at least $0.000053387129427 N-o(N)$ omissions on vertices that are
incident to no triple of primitive height $c\le 23\,112\,607\,500$.
These vertices also avoid $A_{160000}\cup D$ as defined in the
[overlap note](overlap.md). A separate version gives
$0.000053322058601 N-o(N)$ outside $A_{205000}\cup D$, where $A_b$
uses only triples whose primitive entries have no prime factor above
$b$. Both conclusions use the same earlier exterior tables and an
additional computer-assisted count.

**Application with a missing hypothesis.** Section 4 gives a way to
check the earlier 4.354616974-per-million budget by adding reciprocals
of exceptional heights. We have no inventory of the exceptional shapes
used by iterations 14 and 17. The application to their accounting is
conditional. None of the credits in this note should be added to the
earlier exterior credit.

## 1. Which vertices remain isolated?

Use the notation of [the exterior construction](exterior.md) and
[the first isolation test](overlap.md#1-removing-potentially-overlapping-rows).
Here $P=5003$, $L=160000$, $B=14000000$. We start with the rows
retained by that test, whose total guaranteed credit is 57.562506493
per million. A row is
$$
 ted\{pq,ps,qs\},\qquad s=hr,\quad h=2^k a,\quad
 q\max(p,s)\le N/(ted)<3sp.
$$
Here $L<p<q$ and $r>P$ are primes. The signs are $s=p+q$ or
$s=q-p$. Write $Y=L+5000i$, $0\le i\le18$.
A hit is a row prime among $p,q,r$ in $(L,Y]$. The factor $d$ has
no primes through $Y$, even for the first progression tier.

Keep all rows with no hits. If $r\le L$ (mixed), drop any row
with a hit. For $r>L$ (pure), a single hit is allowed only on scales
satisfying
$$
 6hte\le L+1. \tag{1}
$$
Call these scales stable. For now discard any row with two or more hits.
For computational economy when $h>32$ and $Y>L$, count every pure row
as having one hit. Indeed $p>s/4$ for sums and $p>2s/3$ for differences,
so if $r>L$ and $h>32$, both $p,q$ exceed 250000.

We need the stronger conclusion of the first isolation test. Write
each original retained vertex as $xw$ with $x$ its $L$-smooth part.
Then $N/w<I(x)$ where $I(x)$ is the least maximum of any ordinary
reciprocal triple containing $x$, with no smoothness restriction.
Indeed at cutoff $P$ this follows from $I(t)\ge6t$ and $I(ht)\ge3ht$.
Moving a single medium prime into the label preserves the inequality
by the prime-removal argument of [overlap, section 1](overlap.md).
Consequently $w$ cannot divide the gcd of an incident triple, since
division by $w$ would contradict this ordinary isolation.

Now suppose the vertex belongs to $A_Y$. In a witnessing triple
the part of $w$ above $Y$ divides the gcd. Thus there must be a hit
in $w$, possible only on a stable pure row under the prime rule.
For a pure row, each real block height at cutoff $L$ is
strictly below $3hte$, by the scale window and $6t\le3ht$.
If a hit prime $\ell$ moves into the smooth part, that height becomes
less than $3hte\ell\le\ell(\ell+1)/2$ on stable scales. In a primitive
triple $uv,u(u+v),v(u+v)$ with $u<v$ coprime, any prime $\ell$
dividing an entry forces $u+v\ge\ell$ and $v\ge(\ell+1)/2$.
Thus such a prime would have to be common to the triple before
normalization. As there is just one hit and it occurs once in $w$,
this makes all of $w$ common, a contradiction.

**Height variant.** Put $C_Y=Y(Y+1)/2$. For $C_Y<(L+1)^2$ allow
any number of hits on a stable pure row. This variant excludes every
triple of primitive height at most $C_Y$. Indeed such a triple has
no primitive prime above $Y$. Further, an entry of its primitive
shape cannot contain two factors above $L$, even with multiplicity.
At a putative incidence the full part of the vertex above $L$, except
possibly one prime $\ell\le Y$, divides the common gcd. If there is no
exception we contradict ordinary isolation as above. Otherwise the
exception is a hit, so the row is pure and stable. Dividing out the common
part above $L$ bounds the primitive maximum by the same strict
$3hte\ell$ bound, contradicting (1) and the prime inequality.
This reasoning applies to each vertex separately. It also excludes
all triples in $A_L$, of any height, by construction.

## 2. Computing the retained credit

[band.cpp](../code/band.cpp) groups widths from the inward-rounded
intervals of the [earlier proof](exterior.md#integration), with
$U=10^{20}$. For each pattern, sign and mixed/pure flag let $V$ be the
previous sum of widths and $F_i,S_i$ the sums on rows with at least
one and at least two hits. In a mixed row compare $p,q$ to the cutoff.
In a pure row compare $\min(r,p)$ and $\min(q,\max(r,p))$.
The scan restricts $p\le250000$ unless $L<r\le250000$ and $h\le32$.
For larger $h$ the possible missed first hit is covered by replacing
$F_i$ with $V$ for pure rows when $i>0$. No second hit can be missed.
For the height variant set $S_i=0$ when $C_Y<(L+1)^2$.

Let $W$ denote the downward-rounded total reciprocal weight of $(t,e)$
after the first isolation test and $T$ its downward-rounded stable
weight. In [band.py](../code/band.py) the lower limit for an optional
prime $e$ is $6ht-1$ and the new upper limit is
$\lfloor(L+1)/(6ht)\rfloor$. The unit multiplier remains subject to
(1) for the stable weight. For pure nonprogressions count
$$
 \frac{\rho(B)}U\big((V-F_i)W+(F_i-S_i)T\big),
 \qquad \rho(b)=\prod_{\ell\le b,\ \ell\ {\rm prime}}(1-1/\ell).
$$
For mixed rows retain just the first term with the mixed weight.
All factors are nonnegative and rounded down.

For progressions the earlier path optimum counts alternate rows of
each active run. Deleting one active row decreases the optimum by
at most one. Let $J_0$ be the original path integral including the
tier densities but excluding label weights. Write $J_1,J_2$ for the
analogous optima after dropping rows with at least one or at least
two hits respectively, with $J_2=J_0$ in the relaxed height case.
Then $J_1\le J_2$ and the actual retained credit is at least
$WJ_1+T(J_2-J_1)$. This uses the two separate lower bounds on total
and stable weights. Rewriting as $(W-T)J_1+TJ_2$ gives a lower bound
$$
 WJ_0-\frac{\rho(250000)}U\big((W-T)F_i+T S_i\big).
$$
Indeed each deleted row costs at most its rounded width times the
sum of eligible tier densities divided by $U$. The tiers partition
scales free through 250000. The program uses a lower estimate of
$J_0$ and an upper estimate of $\rho(250000)$. No claim about the
rounding direction of the difference of two lower estimates is needed.

## 3. Repairing exceptional shapes

Let $E_N$ be the union of vertices retained in the chosen variant.
Given any full cover, remove its vertices in $E_N$. Only triples
touching $E_N$ can have lost coverage. For an exceptional primitive
shape of height $c$ we can restore coverage at cost at most
$$
 0.214855151340\, N/c+O(1).
$$
Here is a uniform calculation of its coefficient. Write $m$ for a
dilation with some multiple entry in $E_N$. Necessarily $m\le N/c$.
Every odd row vertex exceeds $N/6$ by the scale window and $s<2q$.
Every even vertex exceeds $N/3$. Thus $m>N/(6c)$, strengthened to
$m>N/(3c)$ when $m$ is even.

The $P$-smooth part $y$ of $m$ divides $ht$ for some permitted
pattern and label, since the $P$-smooth labels of the row are
$t,ht,ht$. Its part in $(P,L]$ is either 1 or a single prime, the
latter possible only when $t$ is 257-smooth. This includes mixed rows
where that prime is $r$. Enumerate the union of such divisors $y$
and set $b_y=1$ if at least one representation allows a 257-smooth
$t$, and zero otherwise. The remaining factor is free through $L$.
By periodic counting the coefficient is at most
$$
 \rho(L)\sum_y\frac{w_y}{y}
 \left(1+b_y\sum_{P<\ell\le L,\ \ell\ {\rm prime}}\frac1\ell\right),
 \quad w_y=\begin{cases}5/6&y\text{ odd},\\2/3&y\text{ even}.\end{cases}
$$
The parity of $m$ equals that of $y$. This counts a superset of the
possible dilations only once each, regardless of which vertex met
$E_N$. [templates.py](../code/templates.py) rounds each operation
upward on a $10^{-30}$ grid before the final rational division.
One vertex per affected multiple suffices. For a fixed finite set
of shapes the total remainder is $o(N)$.

## 4. A sufficient test for the inherited payments

Retain the rank and numerical assumptions of
[the frontier note, section 1](frontier.md#1-what-must-be-assumed).
Write $I_N=A_{P,H}$ for vertices incident to internal triples in
$P$-blocks through height $H=17800000$. The set $D$ here denotes the
vertices with at least two prime factors in $(257,L]$, counted with
multiplicity. Choose one variant and one cutoff. Let $G$ be its
guaranteed credit as a fraction of $N$.

**Additional hypothesis to check.** Suppose some family of triples
$\mathcal F_N$ suffices for the inherited outside count. Precisely,
every sequence of covers of $\mathcal F_N$ must spend outside $I_N$
at least
$$
 \left(1-C_{23}-\rho(P)\sum_{j=1}^H\frac{R(j)}{j(j+1)}\right)N-o(N).
$$
Here $C_{23}$ and $R$ are the inherited coefficient and paid profile.
Assume every triple in this family either avoids $E_N$ or has primitive
shape in a fixed finite set $X$. Automatic exclusions include triples
supported in $D$, triples internal at $L$, and triples satisfying the
chosen prime or height cutoff. The assumption concerns all payments
still in force, including those inherited from iterations 14 and 17.

Remove $E_N$ from a full cover and repair $\mathcal F_N$ by section 3.
Apply the hypothesis to this repaired cover. Even if every repair
counts outside $I_N$, the original cover pays the displayed amount
outside $I_N\cup E_N$ less at most
$\kappa N\sum_{\sigma\in X}1/c_\sigma+o(N)$ with
$\kappa=0.214855151340$. Independently the original cover pays the
frontier ranks inside $I_N$ and at least $GN-o(N)$ on $E_N$.
These three regions are disjoint. Thus
$$
 \limsup f(N)/N\le
 0.827549195312679-G+\kappa\sum_{\sigma\in X}1/c_\sigma .
$$
Use each distinct shape once even if multiple stages used it.
The target 0.827495987423160 follows if
$$
 (0.000057562506493-G)+\kappa\sum_{\sigma\in X}1/c_\sigma
 \le 0.000004354616974.
$$

The height variant gives the following sufficient limits. The last
column uses $c_\sigma\ge C_Y+1$ after removing protected shapes.

| $Y$ | $C_Y$ | $10^6 G$ | remaining budget per million | sufficient upper limit on $\#X$ |
|---:|---:|---:|---:|---:|
|160000|12800080000|57.562506493|4.354616974|259428|
|200000|20000100000|54.297503627|1.089614108|101428|
|215000|23112607500|53.387129427|0.179239908|19281|

At 220000 the computed 53.103716607 per million is insufficient.
For the prime variant at 205000 the credit is 53.322058601 per
million, leaving 0.114169082 per million for repairs. The alternatives
cannot be summed.

The [inheritance manifest](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/inheritance.json)
does not establish the additional hypothesis. The number of ranks or
thresholds alone gives no bound on the number of shapes used in their
proofs. The actual loss for iterations 14 and 17 remains unknown.

## 5. Reproduction

From the problem directory first use the [exterior replay](exterior.md)
to regenerate the underlying tables if needed. The first two commands
below use the saved tables. The last two test a smaller instance against
direct enumeration and regenerate the full band table for comparison.

~~~sh
python3 code/band.py
python3 code/templates.py
c++ -O3 -std=c++17 code/band.cpp -o /tmp/band302
python3 code/band_test.py /tmp/band302
python3 code/band.py /tmp/band302
~~~

Each [table](../code/band.tsv) row starts with $k,a$, the difference
flag and the pure flag. The next 18 cells give successive increments
of the scanned first-hit width and the last 18 those of the second-hit width.
The scripts report credits and spare amounts in units of $10^{-15}$
rounded down. The small test checks the enumeration only.
