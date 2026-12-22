# A common prime-factor barrier for middle denominators in Erdős 302

David Rosa · 22 December 2026

Research note developed with OpenAI Codex (GPT-6). Preliminary.
No human verification claimed. Unmarked logarithms are natural.

Let $f(N)$ be the largest size of a subset of $[1,N]$ containing no
distinct $a,b,c$ with $1/a=1/b+1/c$.

**Theorem.** For all sufficiently large $N$,
$$
 f(N)\ge (5/8+e^{-62})N.
$$

This sharpens the explicit increment in our [previous note](lower.md).
The strict improvement over Cambie's $5/8$ was already obtained by
[Khanukov using Della Pietra's work](https://github.com/khanukov/erdos302).
The new argument imposes one barrier on each possible middle entry.
It uses positive association for overlapping divisor events, a
Poisson bridge for simultaneous control of initial scales, and a
terminal weight even when testing an earlier divisor pair.

## 1. Setup and the union at a middle entry

Write $P(z)=\prod_{p\le z}(1-1/p)^{-1}$. Take $Z$ the first prime
with $L=\log P(Z)\ge36$. The [elementary product bounds](rate.md)
$\log z\le P(z)\le e^6\log z$ imply $\log\log Z\ge30$ and
$36\le L<36.01$ by the size of the final jump.

Use the odd integers through $N/4$, all integers above $N/2$ through
$N$, and the additions
$$
 E=\{b=2m:N/5<b\le N/4,\ m\text{ has no prime divisor through }Z\}.
$$
Their added density tends to $e^{-L}/40$. As in section 2 of
[lower.md](lower.md), every conflict ordered $a<b<c$ has $a$ odd
and $b\in E$. Indeed a smallest entry above $N/5$ and at most
$N/4$ would require either $b\le N/4$ giving $a\le N/5$, or both
larger entries above $N/2$ giving $a>N/4$. The smallest entry cannot
exceed $N/2$. For odd $a$ both other entries must be even.

Write $(a,b,c)=d(uv,u(u+v),v(u+v))$ with coprime $u<v$ by reducing
$b/c=u/v$. Then $u,v,d$ are odd. Put $w=(u+v)/2$. For fixed $b=2m$
the witnesses are indexed by
$$
 u<w\le3u,\quad (u,w)=1,\quad uw\mid m,\quad
 v=2w-u,\quad d=m/(uw).
$$
Indeed $v/u=c/b<5$. Conversely these formulas reconstruct the triple,
subject to the endpoint membership tests. Since $w>1$ we have $v>Z$.

Fix any primitive cutoff $R>Z$ on $v$, and take $N\to\infty$ first.
As in [lower.md](lower.md), we use the
[known truncation limit](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density)
to let $R$ tend to infinity afterwards. For each fixed cutoff all
prime lists are finite. Conditional on $b\in E$, the exponents of $m$
at primes $p>Z$ are independent in limiting density with tails
$\Pr(\nu_p\ge i)=p^{-i}$ by periodic counting and then removing
exponent caps. We work in this product law below. Given divisibility
by any fixed $l$ free of primes through $Z$, the exponent vector is a
fresh vector plus the exponents of $l$, and the event has probability
$1/l$.

For $J=2^j\le v<2J$ set
$$
 Y=J^{1/192},\qquad h=\max(0,\log P(Y)-L),\qquad
 \Omega_h(n)=\sum_{Z<p\le Y}\nu_p(n).
$$
Use the same notation at any prime cutoff, with time the corresponding
logarithmic product increment. Put $H$ equal to the first such time
at least 900, so $900\le H<900.001$. Only the scales from
$j_0=\lfloor\log_2 Z\rfloor$ through $\lfloor\log_2 R\rfloor$ are needed.

## 2. A decreasing event for all scales

Keep a middle entry only on the following event $F$ for $m$:
$$
 \begin{aligned}
 \Omega_h(m)&\le0.9h+1 &&(h\le H),\\
 \Omega_H(m)&\le810,\\
 \Omega_h(m)-\Omega_H(m)&\le 1+0.015(h-H)/\log(1.015) &&(h>H).
 \end{aligned}
$$
This is decreasing in every exponent, including in the last line
where the difference counts only later primes. We claim
$\Pr(F)>e^{-20}$.

Place consecutive intervals of lengths $-\log(1-1/p)$ for the primes
above $Z$ up to the largest required cutoff, including the prime at
$H$. In a rate-one Poisson process each interval is nonempty with
probability $1/p$, independently. Couple this indicator to
$1_{p\mid m}$ and sample the positive exponents conditionally.
Except on a set of probability at most $\sum_{p>Z}p^{-2}\le 2/Z$,
no exponent exceeds one. On that event Poisson counts dominate exponent
counts on every union of whole intervals.

Require exactly 810 points through time $H$. Conditional on this,
the counts in 810 equal bins are exchangeable. At least one cyclic
rotation has every prefix sum at most its length, by starting after
a maximum of the centered partial sums (subtract one per bin).
With probability at least $1/810$ this holds in the original order.
Every partial bin then gives a count through time $h\le H$ bounded
by $810h/H+1\le0.9h+1$.

After time $H$ let $X(s)$ count new points through elapsed time $s$.
The independent-increment martingale
$1.015^{X(s)}\exp(-0.015s)$ exceeds $1.015$ at one of the tested
times with probability at most $1/1.015$, by partitioning by first
crossing. The two time ranges are independent. Hence
$$
 \Pr(F)\ge e^{-900.001}\frac{900^{810}}{810!}
           \frac1{810}\frac{15}{1015}-2/Z>e^{-20}.
$$
The [rational checks](../code/middle.py) verify this numerical margin.

## 3. Small and intermediate divisor events

We may discard an entire middle entry if **any** divisor witness
occurs, ignoring endpoint tests here. Each witness with $uw$ free
of primes through $Z$ has probability $1/(uw)\le10/J^2$, since
$u\ge J/5$ and $w>J/2$. For every scale we sum over the enlarged box
$1\le u,v\le2J$ after taking this upper bound. On valid witnesses
the odd prime factors of $w$ equal those of $u+v$ with multiplicities.

We use the two-variable sieve of [lower.md, section 5](lower.md)
with medium weights $x=0.3,y=1$ or with no medium primes. Explicitly
the box average of the indicator that $u,u+v$ avoid odd prime factors
through $\min(Y,Z)$, times $0.3^{\Omega_h(u)+\Omega_h(u+v)}$, is at most
$$
 12P(\min(Y,Z))^{-2}\exp(-1.4h+10/Z).
$$
The same proof applies because the third activation probability is zero
and each of the other two is $0.7$ above $Z$. When $h=0$ the exponential
factor can be omitted. This counts all candidate pairs, including
possible duplicates of a divisor product.

For $h=0$ the probability of any witness is bounded by
$$
 \sum_{j\ge j_0}480(300/j)^2<1/100,
$$
where we have enlarged the numerical sum and used
$P(Y)\ge\log Y\ge j/300$. Avoidance of all such witnesses is
decreasing in the exponents. Thus its intersection with $F$ has
probability at least $0.99\Pr(F)$, even for overlapping witnesses.
For two decreasing functions of one variable the covariance is
nonnegative by taking differences on independent copies. Conditioning
on one coordinate and inducting proves the same product inequality
in multiple independent coordinates.

For $0<h\le H$ we bound the union **inside** $F$. Put
$$
 U(m)=0.3^{\Omega_h(m)}0.9^{\Omega_H(m)-\Omega_h(m)}.
$$
On $F$, $U(m)^{-1}\le3^{0.9h+1}0.9^{-810}$.
By the shifted law at a fixed product $l=uw$, the mean of $U$
on its divisibility event (including the event probability) is at most
$$
 l^{-1}0.3^{\Omega_h(l)}\exp(-0.7h-0.1(H-h)+10/Z).
$$
Indeed for a prime with weight $s$ the mean factor is
$(1-1/p)/(1-s/p)$ with log at most $-(1-s)/p$. The sum of
$1/p$ over each range differs from its log product increment by at
most $2/Z$. We omitted a factor at most one from primes of $l$
above the current scale.

Multiplying and applying the box estimate gives for this scale at most
$$
 1440 e^{-2L}
 \exp\big(-0.1H-810\log(0.9)+20/Z-(2-0.9\log3)h\big)
 \le 1440 e^{-2L-4.5} e^{-1.01h}.
$$
For $M=300e^L$ we have $e^{-h}\le\min(1,M/j)$, so for $s>1$
$$
 \sum_j e^{-sh}\le Ms/(s-1)
$$
by integrating the decreasing majorant from zero. The total probability
lost here is less than $e^{18-4.5-L}\le e^{-22.5}$.
Combining the two ranges leaves at least $0.8e^{-20}$ conditionally
on $E$, or $e^{-L-20}/50$ of the ambient interval. Each surviving
middle has passed the tests on *all* these scales.

## 4. Late witnesses

Apply to all vertices the second martingale deletion of
[lower.md, section 3](lower.md), now at threshold $e^{L+27}$.
In detail, for any relevant $h$ remove $n$ if
$$
 1.37^{\Omega_h(n)}>
 e^{L+27}\prod_{Z<p\le Y}\frac{1-1/p}{1-1.37/p}.
$$
The normalized products have mean one and independent multiplicative
increments in the ambient limiting law. The cost is at most $e^{-L-27}$.
For $h>H$ use
$$
 x=1.015^{-55},\quad y=1.37^{-0.55},\quad
 A=4-2xy-y^2-xy^2,\quad W=x^{\Omega_h(b)}y^{\Omega_h(a)+\Omega_h(c)}.
$$
Every surviving conflict satisfies
$$
 W^{-1}\le\exp\big(55\cdot811\log(1.015)+0.825(h-H)
             +1.1(L+27+0.37h+10/Z)\big).
$$
Here $\Omega_h(b)=\Omega_h(m)$ and we used the last two conditions
on $F$. As in [lower.md, sections 4–5](lower.md), the limiting sum of
weights divided by $N$ at this scale is at most
$$
 48e^{-3L-Ah+20/Z}.
$$
Indeed enlarge to $u,v\le2J,d\le N/J^2$. The rough $d$ factor
has mean at most $e^{-L-(1-xy^2)h+10/Z}$ and the box factor for
$u,v,u+v$ uses activation probabilities $1-xy,1-y^2,1-xy$ above $Z$
and the same two odd-prime exclusions below. All conditions used for
these upper bounds are necessary or relaxed from necessary conditions.
This estimate includes conflicts with both larger entries added.

The rational checks in [middle.py](../code/middle.py) give
$A-0.825-1.1\cdot0.37>1.006$ and
$55\cdot811\log(1.015)-0.825H<-77$.
Extract $e^{-0.005H}$, sum $e^{-1.001h}$ as above and use
$\log(300\cdot1001)<13$. The resulting ambient cost of deleting one
middle for each remaining conflict, counting repeats as an upper bound,
is at most
$$
 \exp(4-1.9L-77+29.7-4.5+13+L)<e^{-L-30}.
$$
Here $48e^{31/Z}<e^4$ and $L<36.01$. The retained gain is therefore at
least $e^{-L}(e^{-20}/50-e^{-27}-e^{-30})>e^{-L-25}>e^{-62}$
in the limit at every fixed cutoff. Passing to the full density proves
the eventual assertion by the strict margin.

The barrier controls the union at small and intermediate scales. For
late scales the proof can still charge one middle more than once.
The gain is far below the known upper estimate. No identification of
the optimum is claimed.

## 5. Scope and reproducibility

Even dropping all roughness restrictions except oddness of $m$, the
additions are confined to $b\equiv2\pmod4$ in an interval of length
$N/20$. Thus any construction inside this template has density at most
$5/8+1/80=51/80$. In particular no refinement of overlap accounting
alone inside this template can reach the [previous upper estimate](prime-paths.md).
That estimate is only an upper bound and need not be sharp.

Run `python3 problems/302/code/middle.py` from the repository root.
Besides checking constants, it reconstructs every conflict in nine finite
examples in two ways. It enumerates primitive parameters and separately
scans divisor pairs at each added middle. Counts of unordered pairs of
conflicts distinguish equal and different dyadic scales of $v$.
The script verifies the retained set by checking all triples after
removing every conflicting middle. The examples use small cutoffs without
the prime-factor barrier. They do not extrapolate to the limiting claim.
