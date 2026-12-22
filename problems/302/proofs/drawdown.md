# A limitation on exact exchanges from prime 727 onwards

David Rosa · Erdős 302 · Developed with OpenAI Codex (GPT-6)

Use the stage graphs $G_j(h)$ of reciprocal triples on numbers through
$h$ supported on the first $j$ primes in the order $3,2,5,7,\ldots,5003$.
Let $J$ be the final stage, $P=727=p_s$, $X=63000000$, and $U_j$
the [second-sweep profiles](sweep.md#3-two-sweeps-with-reverse-updates).
Write $\tau_j$ for the true minimum cover sizes. All functions of
height vanish at zero. Use the same input hypotheses and exterior
credits as [the joint projections](joint-prices.md#5-final-comparison-and-reproduction).

**Theorem.** Start at $U$, freeze stages strictly before $s$, and
allow arbitrary repetitions of the following operations at all
integer heights through $X$.

* Retain a lower bound at a larger height of the same stage.
* At $j\ge s$ sum the bounds at $(j-1,h)$ and $(j,\lfloor h/p_j\rfloor)$.
* From $j$ to $i$ with $s\le i<j$, subtract any upper bound on the
  net price $\tau_j(h)-\tau_i(h)$ at the same height. Allow the
  exact difference, hence all replacements in old minimum covers.

Take maxima freely. Above $X$ continue by the ordinary split alone.
With the fixed exterior credits these operations cannot certify a
density ceiling below **0.827497863788766**. Starting instead with
the improved combined profiles of [the experiment](rotation.md) and
then freezing the stages strictly before 727 at their improved
values, the analogous lower endpoint is **0.827496065086499**.
Both exceed the target 0.827495987423160. This concerns the method.
It does not bound the true density from below.

## 1. Majorant

Put $u_k(h)=U_k(\lfloor h/p_k\rfloor)$ and
$d_k=U_k-U_{k-1}-u_k\ge0$. Above $X$ these corrections vanish.
Define
$$
 F=U_J-\sum_{k>s}u_k=U_s+\sum_{k>s}d_k,\qquad
 T(h)=\max_{0\le t\le h}F(t).
$$
Take any nonnegative nondecreasing $E$ majorizing $T-U_s$
through $X$, with $E(0)=0$. Through $X$ set
$$
 B_s(h)=T(h)+\sum_{a\ge1}E(\lfloor h/P^a\rfloor),
$$
$$
 B_j(h)=B_{j-1}(h)+\min\{\tau_j(\lfloor h/p_j\rfloor),
                              B_j(\lfloor h/p_j\rfloor)\}
 \qquad(s<j\le J).
$$

As in the [earlier majorant](joint-prices.md#4-a-limitation-even-with-optimal-joint-covers),
these functions are nondecreasing and dominate $U$. Indeed by
induction on height each minimum is at least $u_j(h)$, so
$B_j(h)\ge F(h)+\sum_{s<k\le j}u_k(h)\ge U_j(h)$.
All generated bounds stay below the true ranks. They also stay
below $B$. For the split at $s$ use
$B_s(h)-U_s(h)\ge B_s(\lfloor h/P\rfloor)-U_s(\lfloor h/P\rfloor)$
and the frozen preceding stage. For higher splits use the recursion.
For reverse transfers, $G_j$ contains $G_i$ and for each $i<k\le j$
the divisible copy $p_k G_k(\lfloor h/p_k\rfloor)$. These have
disjoint supports by largest prime. Hence
$$
 \tau_j(h)-\tau_i(h)\ \ge\ \sum_{i<k\le j}\tau_k(\lfloor h/p_k\rfloor)
 \ \ge\ B_j(h)-B_i(h).
$$
Monotonicity and maxima preserve the majorant.

## 2. Integrate the corrections before estimating the running maximum

Write $I(g)=\sum_{h\ge1}g(h)/(h(h+1))$,
$\rho_j=\prod_{k\le j}(1-1/p_k)$. In the through-$X$ excess
$T-U_s$ we already know the integral of $F-U_s$ from the
correction sums. Only the difference $T-F$ needs interpolation.

For each $k>s$ let $m_k=\min(\lfloor p_k/2\rfloor,1781)$ and put
$$
 f_k(h)=U_k(\min(\lfloor h/p_k\rfloor,m_k)),\quad
 Z=U_J-\sum_{k>s}f_k,\qquad C=\sum_{k>s}(u_k-f_k).
$$
Then $F=Z-C$. On $[0,X]$, both $Z$ and $C$ are nondecreasing
with increments at most one.

Here are the details for that last assertion. The final $U_j$
increase by at most one, only at smooth heights, by the
[unit-increment argument](joint-prices.md#4-a-limitation-even-with-optimal-joint-covers).
Each increment of $u_k$ can only occur at a height with largest
prime $p_k$. This proves the assertion for $C$. An increment of
$f_k$ occurs at $p_k n$ with $n\le m_k$. At these small arguments
$U_k$ equals the exact ordinary rank by the exact substitution and
validity of the bounds. Thus the [forced jump](sweep.md#3-two-sweeps-with-reverse-updates)
at $p_k n$ is one. The first forward pass of the second sweep
enforces it at every stage from $k$ onwards. The backward pass
cannot erase it, since the rank just before the jump is updated
with the value at the jump minus one. The last split sum has
the same jump at stage $k$ by the divisible child and at later
stages by inheritance from the preceding stage. The forward
maximum preserves it, since both profiles are nondecreasing and
each rises by one there. This proves the assertion for $Z$.

## 3. Cell calculation

At a sample $l$ record $Z(l),c_l,a_l,U_s(l)$, with
$c_l\le C(l)\le a_l$. To bound $u_k(l)$ at $n=\lfloor l/p_k\rfloor$
use zero at zero. Otherwise take the last sample $x\le n$ and the
next $y$. Use $U_k(x)$ below and
$\min(U_k(y),U_k(x)+n-x)$ above. The subtracted $f_k$ values
are exact because the grid includes all heights through 1781.

On $[l,r)$ let $b$ bound the maximum of $F$ before $l$, initially
zero. Then for each $h$ in the cell
$$
 T(h)-F(h)\le a_r+\max\{b-Z(l),-c_l\}.
$$
For an earlier maximum use $Z(h)\ge Z(l)$. For a maximum attained
inside this cell at $t\le h$, cancel $Z(t)-Z(h)\le0$ and use
$C(t)\ge c_l$. For the next cell update
$$
 b'=\max\{b,\min(Z(r),Z(l)+r-l-1)-c_l\}.
$$
In the last cell at $r=X+1$ use $Z(l)+r-l$ and $a_l+r-l$
as upper endpoints valid through $X$. Sharpen the first half of
each cell by replacing $a_r$ by the analogous upper bound at
$m=\lfloor(l+r)/2\rfloor$ for $l\le h<m$, using the same sample
interpolation for each child. Set $E$ to the running
maximum of $b'-U_s(l)$ and zero, updated at each left endpoint.
Let $W$ be the sum of the bounds on $T-F$ over both halves,
with weights $1/l-1/m$ and $1/m-1/r$, respectively. For upward
rounding, use the whole-cell bound with $a_r$ rounded up after
weighting and subtract $(a_r-a_m)(1/l-1/m)$ rounded down.

The total integrated excess at stage $s$ through $X$ is at most
$$
 A=\sum_{k>s} I(d_k)+W+
 \sum_{Pl\le X}\frac{E(l)-E(l-1)}{(P-1)l}.
$$
Each jump of $E$ is repeated at $P^a l$ for $a\ge1$, of total
weight $1/((P-1)l)$ over all heights. For $h>X$ continue $B_s$ with the split
using the frozen lower stage. Its excess over $U_s$ then repeats
the excess at $\lfloor h/P\rfloor$. The through-$X$ excess extended
by zero and repeated at all powers $P^a$, $a\ge0$, majorizes this
continuation. A repeated interval has weight scaled by $P^{-a}$,
so $PA/(P-1)$ suffices for the excess including the tail.

Finally use only splits above stage $s$, which majorize the
recursion in section 1. Since $I(g(\lfloor h/p\rfloor))=I(g)/p$,
a pure split preserves the integral multiplied by the stage
coprime density. The internal omission mass is bounded above by
$$
 \sum_{k\le s}\rho_{k-1}I(d_k)+\rho_s\frac P{P-1} A.
$$
This uses $U_0=0$ and $\rho_0=1$.

## 4. Keeping the gains already achieved below 727

Let $V$ denote the combined profiles, and let $R(h)$ be the running
maximum through $h$ of their projected anchors at stage $s$,
defaulting to zero. Then $R\le V_s$ by forward closure. Also $R\le T$.
Indeed in the descending projection, at each stage $j\ge s$ the
nondecreasing function
$$
 T+\sum_{s<k\le j}u_k
$$
dominates $U_j$. Subtracting a reverse price respects these functions
by the disjoint child bound in section 1. Maxima and retaining earlier
heights also respect them. The projections are made from $U$ before
the final forward closure.

Now use $V$ as the starting point and freeze its stages strictly
before $s$. In $B_s$ replace $T$ by $\max(T,V_s)$, keeping the
same repeated $E$ terms. Its excess over $V_s$ dominates the excess
at the divisible child because $(T-V_s)_+\le T-U_s\le E$.
Together with the split inequality for $V_s$, this handles splits
at $s$. Higher majorants still dominate all projected anchors by
the induction of section 1, since each minimum in their recursion
is at least $u_k$. Thus they dominate $V$ by forward induction,
and continue to bound all subsequent operations.

In estimating the excess above $V_s$ use
$$
 (T-V_s)_+\le T-U_s-(R-U_s)_+.
$$
This follows by subtracting $\min(T,V_s)-U_s\ge(R-U_s)_+$.
On each cell subtract at least $(R(l)-U_s(r))_+(1/l-1/r)$,
using $U_s(l)+r-l$ as an upper endpoint in the final cell.
Write $O$ for the sum rounded down cell by cell. Beyond $X$
both the starting and bounding profiles use the split with the
same frozen preceding stage, so the tail argument still applies.
The new cap is
$$
 \rho_s I(V_s)+\rho_s\frac P{P-1}(A-O).
$$
Compute the first term from the combined correction sums through
stage $s$, with the same rounding allowance.

## 5. Replay

[The checker](../code/drawdown.py) rounds each cell and repeated
jump payment up in units of $10^{-24}$ and allows $X$ such units
per stage for the flooring of the [stored correction sums](../code/sweep.tsv).
It gives $W\le0.003183548994507912083552$ and the repeat term at
most $0.000002639389417274691859$. The internal cap rounds up to
0.172262072627308. With the combined profiles the overlap is at
least 0.000347836178863058662888 and the internal cap rounds up to
0.172263871329575. Subtract each unrounded cap and the same fixed
exterior credits from one, rounding down to obtain the theorem.

The [table](../code/drawdown.tsv) has columns
$l,Z(l),c_l,a_l,U_s(l),a_m$ and the combined projected rank
at $l$ (zero for no improvement).
Run from the problem directory with assertions enabled.

~~~sh
python3 code/drawdown.py --table
~~~

The [complete replay](rotation.md) also regenerates the table from
the second sweep. With intermediate files available, pass the binary sample stream
and the combined projection file, in that order, in place of the table flag.
