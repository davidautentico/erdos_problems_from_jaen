# Signed moments and the number of compatible prime-row tables

David Rosa · Partial result for Erdős #287 · 23 December 2026

A prime $p>\sqrt M$ forces the selected multiples $jp$ in a
representation of one with maximum denominator $M$ to have
$\sum_j 1/j=0\bmod p$. Avoiding two consecutive omissions can
force several such sites to be included together. We study how
much information about these requests survives when we keep
parity counts and congruences across deletions.

* At 331, six signed moment equations leave very many local
  possibilities, even if eleven reflected pairs are specified.
  Both false conflicts from the [parity note](size-classes.md)
  survive the equations on a system of 99 nodes. An **ordinary**
  second moment already excludes these two particular tables.
* In an asymptotic range of rows relevant to #287 we determine
  the leading logarithm of the number of compatible integer
  parity tables even with **all** signed moments given modulo
  any power of $p$ and all ordinary counts fixed exactly.
  This measures ambiguity of multiplicities. It persists even
  if we give the actual answers with counts at every request.

## 1. The test

Use the [parity note, §§1–3](size-classes.md). For an odd prime
$p$, let $J$ have $n<p$ sites with nonzero weights $w_j$ in
$\mathbb F_p$, usually $1/j$. At node $A\subseteq J$, $|A|\le d<n$,
write $R=J\setminus A$, $m=|R|$, $v(T)=\sum_{j\in T}w_j$,
$V=v(R)$. Write $K_A^e,K_A^o$ for the true numbers of even and
odd subsets of $R$ by sum residue. The mandatory counts $L_A^e,L_A^o$
include each subset with size or complementary size at most $r$,
once. Superscripts $+,-$ give the sum and difference of the
two classes. With $\tau_w f(x)=f(x-w)$,
$$
 K_A^\pm=\prod_{j\in R}(1\pm\tau_{w_j})\delta_0.
$$
Proposed integer counts $E_A,O_A$ must dominate the corresponding
mandatory counts, each total $2^{m-1}$, and respect complementation
$x\mapsto V-x$, swapping classes for odd $m$. Put $U=E+O$ and
$D=E-O$. Require on every edge
$$
 U_A=(1+\tau_{w_i})U_{A+i},\qquad D_A=(1-\tau_{w_i})D_{A+i}.
$$
The extra signed conditions are
$$
 \sum_{x=0}^{p-1}x^jD_A(x)=0\bmod p\qquad(0\le j<m). \tag{M}
$$
They hold for $D_A=K_A^-*h$ with a common integral cyclic
convolution kernel $h$, since each difference lowers polynomial
degree. Conversely, for a zero-total signed table satisfying
the edges, (M) at just one deepest node ensures such a kernel
by [§3 of the parity note](size-classes.md#3-two-alternatives-at-331).

## 2. Distribution at a single node

Take $p=331$, $J=[2,17]$, $d=r=3$, $B=\{2,9,14\}$.
Cofactor 2 is pinned. Joint inclusion needs residue $-v(B)=241$
at $B$. Here $V=282$, $K_B^+(241)=34$ and $K_B^-(241)=-6$.
In order, take the two ordinary tables
$$
 U_A=K_A^+*g,\qquad
 g=\delta_0+P_a+P_b-P_c-P_f,\quad P_s=\delta_s+\delta_{-s},
$$
with $(a,b,c,f)=(38,116,77,105)$ or $(38,144,77,104)$.
Both give $U_B(241)=0$.

At $B$ alone choose one $x$ from each pair $x,282-x$ of
distinct residues. Put $z_x=x-141$. Independently choose
$E_B(x)$ in the inclusive interval from $L_B^e(x)$ to
$U_B(x)-L_B^o(x)$ of length $s_x=1+U_B(x)-L_B^+(x)$.
The reflected counts are forced and valid by complementation.
The fixed point 141 takes equal counts, valid for both tables.
This automatically gives the correct totals. The six centered
moments in degrees $1,3,\ldots,11$ form a constant vector plus
$$
 4\sum_x E_B(x)(z_x,z_x^3,\ldots,z_x^{11}).
$$
All centered even moments vanish by antisymmetry, so setting
this vector of six moments to zero is equivalent to (M).

**Claim.** For any prescribed vector in $\mathbb F_{331}^6$
the number of choices giving it is
$$
 (1+\theta)\,331^{-6}\prod_{\text{free pairs }x}s_x.
$$
With all pairs free, $|\theta|<10^{-6}$. Even after fixing any
eleven or fewer pairs to arbitrary allowed counts, $|\theta|<1/2$.

**Proof.** By finite Fourier inversion the relative error is at
most the sum over nonzero characters $\lambda$ of the products of
absolute normalized geometric sums. At a free pair the frequency is
$Q(z_x)=4\sum_{i=0}^5\lambda_i z_x^{2i+1}$. Its absolute least
residue $b$ is zero at most five times, by oddness and the root
at zero. Each positive $b$ occurs at most eleven times because
each occurrence yields a distinct root of $Q(z)=b$ on choosing
the appropriate sign of $z_x$.

Reserve twelve free pairs. On any six of them evaluation is an
isomorphism by Vandermonde on distinct nonzero squares, with
nonzero column scalings. For a length $s\le p$ the sum of squared
normalized magnitudes over frequencies is $p/s$ by orthogonality.
Thus Cauchy–Schwarz on the two groups of six bounds the sum over
all characters of the product on the reserve by
$p^6/\sqrt{\prod_{\rm reserve}s_x}$.

On the other pairs sort $b$ increasingly and index from zero.
Then $b_i\ge m_i=\max(0,1+\lfloor(i-5)/11\rfloor)$. For $m_i>0$,
$$
 \sin(\pi b_i/p)\ge \sin(\pi m_i/p)\ge 3.1m_i/p.
$$
Indeed $m_i\le15$ and one can use $\sin y\ge y-y^3/6$ at
$y=3.14m_i/p$. Hence the normalized geometric sum has magnitude
at most $1/\max(1,31s m_i/(10p))$, including $m_i=0$.
The product of these bounds is largest for decreasing $s$.
For $s\ge t$ the ratio $\max(1,sy)/\max(1,ty)$ is nondecreasing
in $y\ge0$, which proves the interchange.

Sort all lengths decreasingly and drop the first $k$ for
$k=0,11$. Any other removal of $k$ lengths leaves each order
statistic at least as large. Reserve twelve consecutive positions
in the remaining list starting at the following zero-based indices.

| Pairs fixed | First table | Second table |
|---|---:|---:|
| 0 | 145 | 133 |
| 11 | 131 | 112 |

For the remaining $153-k$ unreserved lengths $s_i$ in decreasing
order the [integer checker](../code/moments.py) verifies
$$
 \left(Cp^6(10p)^{153-k}\right)^2 <
 \left(\prod_{\rm reserve}s_x\right)
 \left(\prod_i\max(10p,31s_i m_i)\right)^2,
$$
with $C=10^6,2$ respectively. Both factors on the right are
monotone in every sorted length. This proves the claimed bounds.
For fewer than eleven fixed pairs one may sum the estimates after
fixing additional pairs.

## 3. Simultaneous integer certificates

For either ordinary table take all $A$ with $|A|\le3$ and
$|A\setminus B|\le1$. These are the target triple, all 39
single exchanges and all their ancestors. **Both alternatives
satisfy the entire test including (M) on this family.**

The two lines of [data](../code/moments.txt) give $h(1),\ldots,h(165)$
in table order. Extend evenly with $h(0)=0$ and take $D_A=K_A^-*h$.
Then (M), reflection, the edges and zero total follow immediately.
Also $h\equiv g-1\bmod2$ entrywise, so $D_A\equiv U_A\bmod2$
as the signed product kills constants. The checker expands both
products, checks all 99 nodes and 220 edges of the family, and
verifies $U_A\pm D_A\ge2L_A^{e,o}$ there. Run from repository root

~~~sh
python3 -B problems/287/code/moments.py
~~~

The search used lattice reduction and a bounded search for short
vectors with weights favoring small intervals. Only the displayed
integer witnesses are needed for verification. Their respective
norms $\min_c\sum_x|h(x)-c|$ are 83881 and 132625. The checker
also examines the full 697 nodes. The first witness fails the
class bounds on 3 pairs and 310 triples, the second on 5 pairs
and 309 triples. Feasibility on the full family with (M) and
these fixed $U$ is unresolved.

**Two stronger checks.** The true ordinary second moment is
$2^{m-2}(V^2+\sum_{j\in R}w_j^2)\bmod p$ by expanding the square.
Convolution by $g$ changes it by $2^m\cdot 2(a^2+b^2-c^2-f^2)$
since $g$ has mass one and first moment zero. At $B$ the changes
are 34 and 96 modulo 331. Thus adding this ordinary condition
immediately rules out both examples. Separately, prescribing the
true signed moments through degree 330 modulo 331 forces
$D_B=K_B^-\bmod331$ by Vandermonde. Since
$\max U_B+\max |K_B^-|<331$ in each case this forces equality
over the integers, and the checker finds 150 and 190 entries
incompatible with integrality or the class bounds. Neither extra
check follows from (M) at the target.

## 4. Counting tables with all moments prescribed

Take $1\le d<n<p$, put $t=(p-1)/2$, and let $P=p^k$ for
any integer $k\ge1$. Suppose the true surplus over the mandatory
count in **each** class, node and residue is at least $S>0$.
Let $N$ count distinct compatible integer tables of §1 subject to
$$
 U_A=K_A^+,\qquad
 \sum_{x=0}^{p-1}x^j(D_A(x)-K_A^-(x))\equiv0\bmod P
 \quad(0\le j<p)
$$
at every node. The residues in these sums use their indicated
integer representatives. Vandermonde has determinant coprime to
$p$, hence the moment conditions are equivalent to entrywise
congruence modulo $P$, and imply agreement for all higher powers.
In particular they include (M).

**Bounds.** Put
$$
 R_0=\max\{1,np/((p-1)d)\},\qquad
 H_*=\sqrt p\,p^{(n+1)/(p-1)}(eR_0)^d .
$$
Then
$$
 \max\{1,(S/(P H_*))^t\}\le N\le (1+2^n/P)^t. \tag{1}
$$
The same bounds hold if we instead fix $D$ exactly and prescribe
the ordinary moments modulo $P$. If both sets of moments are
prescribed modulo $P$ with neither table fixed, the bounds hold
with exponent $2t$ and $S$ replaced by $S/2$. In each version,
$P>2^{n-d}$ implies uniqueness.

For the upper bounds, reflection determines each root vector from
one value per nontrivial pair and its total. The unpaired entry is
either zero by antisymmetry or fixed by the total. If $U$ is fixed,
each free $E$ entry is fixed modulo $P$ since two is invertible.
It lies in $[0,2^n]$. If $D$ is fixed the same applies. If neither
is fixed use both $E,O$ on each representative. Each root determines
all descendants since $1+\tau_w$ is invertible over the reals for
odd $p$, and $1-\tau_w$ is invertible on zero-total vectors.
The uniqueness assertion follows by taking the counts at depth $d$
where each class has total $2^{n-d-1}$, then using the edges upward.

**Constructing many integer tables.** Write $\epsilon=-1$ when
varying the signed counts and $\epsilon=1$ when varying ordinary
counts. For an integer vector $h$ of total zero with $h(-x)=h(x)$ set
$$
 F_A=K_A^\epsilon*h,\qquad
 E_A=K_A^e+P F_A,\qquad O_A=K_A^o+\epsilon P F_A ,
$$
where $K_A^\epsilon$ denotes the corresponding product with sign
$\epsilon$. The edges, totals, reflections and congruences hold.
It suffices that $|F_A(x)|\le S/P$ everywhere. Distinct kernels
give distinct tables by invertibility on zero-total vectors.
For the two simultaneous perturbations use independent kernels,
each with budget $S/(2P)$, and add their corrections. Their sum
and difference recover the two perturbations.

Put $\zeta=\exp(2\pi i/p)$ and
$$
 \sigma_a=\max_{|A|\le d}
 \prod_{j\notin A}|1+\epsilon\zeta^{a w_j}|\qquad(1\le a\le t).
$$
All factors are nonzero. Consider the lattice of vectors
$(\sigma_a\widehat h(a))_{a=1}^t$ with the unnormalized Fourier
transform. Its covolume is
$$
 p^{(t+1)/2}\prod_{a=1}^t\sigma_a.
$$
Indeed the independent coordinates are $h(j)=h(-j)$ for
$1\le j\le t$, with $h(0)=-2\sum_{j=1}^t h(j)$. The transform
matrix before scaling has entries $2\cos(2\pi aj/p)-2$ and Gram
matrix $p(I+2\mathbf1\mathbf1^T)$ by orthogonality on the full
group, halving for the frequency pairs. Its squared determinant
is $p^t(1+2t)=p^{t+1}$.

A translate of the cube of side $S/P$ contains at least its volume
divided by the covolume in lattice points. This follows by averaging
over a fundamental parallelepiped, since the translates tile space.
Subtract one of these points from all of them. The resulting distinct
vectors have sup norm at most $S/P$. Fourier inversion now gives
$|F_A(x)|\le (p-1)S/(pP)$ simultaneously, since the zero frequency
vanishes and the other frequencies come in pairs.

**Cost of the deletions.** It remains to show that the covolume
to the power $1/t$ is at most $H_*$. For an undeleted site the
geometric mean of its factor over $a=1,\ldots,t$ is
$p^{1/(p-1)}$ for the minus sign and 1 for the plus sign.
Use $\prod_{i=1}^{p-1}(1-\zeta^i)=p$ and divide the same product
at $\zeta^2$ by this one for the plus sign. At frequency $a$
the increase in log magnitude from deleting up to $d$ sites
is at most
$$
 d\log R_0+\sum_{j\in J}
 \log^+\frac1{R_0|1+\epsilon\zeta^{a w_j}|},
 \qquad \log^+ y=\max(0,\log y).
$$
For each site the absolute frequencies permute $1,\ldots,t$.
The minus factors satisfy $2\sin(\pi i/p)\ge4i/p$, and the
plus factors satisfy $2\cos(\pi i/p)\ge2(p-2i)/p\ge2(t+1-i)/p$.
Thus the average per summand is bounded by
$$
 \frac1t\sum_{i=1}^t\log^+\frac p{2R_0i}
 \le\frac1t\int_0^\infty\log^+\frac p{2R_0 x}\,dx
 =\frac p{2R_0 t}.
$$
Summing gives at most $d$. Including $p^{(t+1)/(2t)}$ from
the unscaled lattice proves the bound and hence (1).

## 5. Precision near the entropy scale

Use [the exact-size estimate (10)](size-classes.md#6-exact-sizes-near-the-entropy-scale)
with $\delta=1/4$, $\eta=3/16$. In its notation $L=\log M$,
$b$ is the least index with at least $M$ distinct rational
reciprocal subset sums on $[1,b]$, $W=b/L$, $H=cb$ and
$T=\exp(\gamma W)$. Use the constants there, so $W\to\infty$,
$W\ll\log L$ and $T<L^{1/4}$. Take
$$
 M/(1.1H)\le p\le M/H,\quad
 J=[\lceil m_0/p\rceil,\lfloor M/p\rfloor],\quad
 2\le m_0\le0.46M.
$$
Here $w_j=j^{-1}\bmod p$ throughout. Fix $0<\alpha<1/2$. Outside $O(M e^{-\eta T/4})$ exceptional
primes, take $1\le d\le\eta T/4$ and $0\le r\le(1/2-\alpha)(n-d)$.

**Conclusion.** In each version of §4, with $l=1$ for one varying
table and $l=2$ for two,
$$
 \frac{\log N}{lt}=\max(0,n\log2-\log P)+o(n) \tag{2}
$$
uniformly in $P=p^k$. This still holds if the true counts of
both classes are required at every $(A,-v(T'))$ for $T'\subseteq A$.
These include all requests to include $T'$ and exclude $A\setminus T'$
when the desired original sum is zero.

Indeed $n\asymp H$, $\log p=o(n)$ and $d=o(n)$. For either parity
at every node choose a size of that parity nearest $m/2$. It lies
strictly between $r$ and $m-r$ for large $M$, and its binomial
coefficient is at least a constant times $2^m/(m+1)$ by the mode
bound and adjacent ratios. By (10) the surplus in each entry is
therefore at least a constant times $2^{n-d}/(p(n+1))$. Use this
as $S$, so $\log S=n\log2-o(n)$ and $\log H_*=o(n)$ by §4.
The two bounds yield (2).

To preserve all the requested entries, group the lattice points
in the translated cube **before** subtraction by their integer
values of $F_A(-v(T'))$ at all requests, separately for each sign.
Any two points give values differing by at most $S/P$ by the
same Fourier inversion. Thus each recorded coordinate has at most
$1+2^n$ choices even when the cube is far from the origin. There are
at most $(d+1)(2n)^d=\exp(o(L))=o(p)$ coordinates per sign.
Keep a largest group and subtract a point in it. All corrections
now vanish at those entries, and the loss in log count is $o(np)$.
This proves the assertion.

In particular, at precision $\log P\le(1-\beta)n\log 2$ for fixed
$0<\beta<1$, exponentially many tables in $np$ remain. These
rows already have full support by (10). A proof about changing
the answer to a request in a shorter row would need additional
information. The estimates here do not close the gap between
finite and eventual exclusion in #287.
