# Keeping the grid next to compulsory omissions

This is a robustness result for the [switch construction](switches.md).
It addresses the specific obstruction at the end of that proof. Use
its notation $M,m,I,X,Y,P,D,z,T$. All constants below may depend on
a fixed $A>0$. Put $K=(\log\log M)^A$.

## Claim

Prescribe any set $H$ of omissions in $I$, each with a prime factor
above $M/K$. Suppose $H$ contains neither endpoint nor two consecutive
integers. For all sufficiently large $M$ there is a starting set
$A_0\subseteq I\setminus H$ and disjoint switches such that

* every combination retains the endpoints, has gaps at most two,
  and has reciprocal sum integral at all primes in $P$,
* the starting sum is $\log3+o(1)$ and every switch has weight in
  $D^{-1}\mathbb Z$,
* every point of $s(A_0)+D^{-1}\mathbb Z$ in $[0.99,1.01]$ is attained.

In particular, given **any subset** of primes above $M/K$, requiring
integrality at these primes and at $P$ is compatible with gaps at
most two and $0<s(A)-1<2/D$ exactly when the union of the prescribed
large primes' multiples in $I$ avoids both endpoints and consecutive
pairs. Indeed at such a large prime $l$, every multiple must be
omitted. Multiplying the sum by $l$ and reducing modulo $l$ would
otherwise give a nonempty zero reciprocal subsum among cofactors up
to $\lfloor K\rfloor$. Clearing $(\lfloor K\rfloor)!$ gives a positive
integer at most $K(\lfloor K\rfloor)!=M^{o(1)}<l$. Conversely the
grid contains a point strictly above one within $1/D$.

This criterion makes no assertion that the full set of primes above
$M/K$ passes the test. For a nonempty example one can take all primes
above $M/2$ when $M$ is composite. Another example takes just the primes in $(0.37M,0.39M)$.
Their doubles are even, far from the primes themselves, and neither
group meets the endpoints for large $M$.

## Protecting neighbours

Every prospective switched site $n$ has all prime factors at most
$Y$ (including the paired sites since $1.02X<Y$ eventually). Thus
$n\notin H$. We must also ensure $n\pm1\notin H$. One sufficient
condition is to force each neighbour to have a prime divisor between
$K$ and $M/K$. Indeed the product of such a prime and a prime above
$M/K$ would exceed $M$.

Choose five distinct odd primes between $2K$ and $4K$ as auxiliary
moduli. Their product and every fixed power of it are
$O((\log z)^{C_A})$ for suitable constants $C_A$. In particular these
quantities are $z^{o(1)}$. We detail the modifications to the seven
sections of the switch proof. Only this proof uses the modified
initial modulus and reserves.

### Starting block

In Section 2 start from $L(z)$ with the full parts at the five
auxiliary primes removed. These parts cost at most $z^5$ in product,
so the same stopping rule gives $Mz^5\le E_0\le1000Mz^6$.
In each block restrict $l$ to odd numbers for which
$n=E_0/(b_i l)$ is 1 modulo the first auxiliary prime and $-1$
modulo the second. These are unit conditions giving a single reduced
class modulo $Q$ equal to twice their product. Require also that the
other three auxiliary primes do not divide $l$. To ensure a single
progression, impose $l\equiv1$ at each of those primes, multiplying
$Q$ by their product. Every $b_i$ is coprime to $Q$.

There are $N\asymp B/Q$ terms. For $h=\lfloor N/2\rfloor$ through
$h+Q-1$ the sums of exactly that many terms each form an unbroken
progression of step $Q$ with span $\gg QN^2$. The starting residues
run through all classes, since the terms have a common unit residue.
The endpoints vary by $O(QB)=o(QN^2)$, so an ordinary consecutive
interval of length $\gg B^2/Q$ survives. This still dominates $R$
in the gcd joins, and the final starting width is
$\gg B/(QM)\gg z^{0.6}/M$.

### Small levels

In Section 3 there are additional levels $q\le T$ for the five
auxiliary primes. The same formula $F=E_0 r^{a-v_r(E_0)}$ applies.
Choose two of the auxiliary primes other than $r$. The condition
$F/w\equiv1,-1$ at them now prescribes a unit class for $w$ modulo
their product. The ten prime factors of $w$ are all larger than the
auxiliary primes. Fix nine and use the tenth to impose this class.
More precisely there are $\gg V/(\log V)^{C_A'}$ admissible products
for a constant $C_A'$ by the Siegel–Walfisz theorem, counting ordered
tuples and dividing by at most $10!$. The size of each variable
is a fixed positive power of $V$ and the moduli are bounded by fixed
powers of $\log V$. Consequently there are
$\gg r/(\log V)^{C_A'}$ distinct residues as in Section 3. If
$r\le(\log V)^{2C_A'+4}$ impose any additional desired nonzero
residue modulo $r$ on the product by the same theorem and CRT. The
group and extra-weight bounds follow.

For Section 4 the fixed part $f$ is coprime to every auxiliary
prime for large $M$, since even its smallest odd prime factor is
at least $q^{0.05}$. The factor $q$ can include at most one auxiliary
prime. Choose two others, impose the neighbour conditions on $qfuv$
by specifying the product $uv$ in a unit class, and repeat the same
argument on the two variable primes. There are
$\gg q^{1.7}/(\log q)^{C_A''}$ products, with each residue occurring
at most $1+2q^{1.7}/r$ times. For $r\le(\log q)^{2C_A''+4}$ the
additional residue condition again follows from Siegel–Walfisz.

### Paired sites

In Section 5 replace the upper threshold $X/100$ by $X/C$, where
$C=100(4K)^5$. Take four distinct auxiliary primes other than $r$,
with product $G$. Impose $p\equiv1\pmod G$ and prescribe $j=tq$
to be congruent respectively to $1,-1,0,2$ at them. Thus $pj$ has
the required first two residues and $p(p-j)$ the last two neighbour
protections. The $t$ interval has length at least $0.05C$, enough to
satisfy its class modulo $G$, enforce parity and avoid $r\mid t$
(use two consecutive representatives of the required parity if
$r$ is odd). Since $t< X/q$, the primes $d$ used in Section 5 are
larger than $t$ and all auxiliary primes.

For detail on uniformity, first use
$H_1=\max(X/q,\log^{8}X)$ for the lower limit of $d$. With
moduli $Gd$ and the two required classes, Bombieri–Vinogradov gives
$\gg X/(\phi(G)\log X\log H_1)$ incidences. Use error
$O(X/\log^{10}X)$. Removing $d^2\mid p-j$ costs
$O(X/H_1+H_1)$, negligible. Dividing by the multiplicity bound
gives $\gg X/\log^3 X$ primes since $G\le\log X$ eventually.
Thus $\gg r/\log^3 X$ distinct residues occur. For
$r\le\log^8 X$ impose the additional unit class at $r$, take
$H_1=\max(X/q,\log^{16}X)$ and use error $O(X/\log^{16}X)$.
The main term loses a factor $r-1$ but still dominates both errors.
All moduli are below $X^{0.49}$ eventually, since $X/q<X^{0.48}$.
This supplies every residue needed as before.

### Top levels, row corrections and final enlargement

For $q>X/C$, the prime-power exclusions in Section 6 still cost
$o(J)$, where $J=M/q$. If $J\ge X/C$, the possible prime powers
lie in $[X/C,CX]$ (including $P$), numbering $O(CX/\log X)$ and
each has at most $C^2$ multiples. Here $C^4=o(\log X)$.

For either sign, a blocked neighbour has $qj\pm1=bl$ with
$b\le K$ and $l$ prime. For each coprime $b$ this puts $l$ in
one reduced class modulo $q$ below $M/b$. Noncoprime $b$ is
impossible. The Brun–Titchmarsh inequality bounds the total by
$O(J\log(2K)/\log M)=o(J)$ since $q/\phi(q)\le2$ and
$M/(bq)\ge M^{1/4}$ eventually. This also applies to the initial
row corrections at $q=p\in P$. All the original size bounds thus
hold for the filtered lists.

The final enlargement simply skips neighbours of $H$. This costs
$o(1)$ mass because $|H|\le\sum_{b\le K}\pi(M/b)\ll
M\log(2K)/\log M$. Start from $I\setminus H$ before making the
row corrections. No omission of $H$ touches a multiple of a prime
in $P$ in the sense of divisibility, since the product of the two
primes exceeds $M$. The new deletions avoid neighbours of $H$,
and remain mutually separated by the original parity and boundary
conditions. The lattice argument now gives the claim.

### The surviving primes

The modification removes the specific obstruction from the last
section of the switch proof if we prescribe the relevant omissions.
But now **every** prime $l$ in $(M/(2K),M/K]$ divides the reduced
denominator of **every** sum on the constructed grid. Indeed, $I$
contains multiples of $l$ and every such multiple stays present.
It cannot also have a prime factor exceeding $M/K$, and all the
correction sites and switch sites have prime factors at most $Y<l$.
Applying the same positive subsum argument with $2K$ in place of
$K$ proves the assertion for the starting sum. Since $l\nmid D$,
every grid shift preserves it.

Consequently the logarithm of the reduced denominator is at least
$(1/2+o(1))M/K$ by the prime number theorem. No combination of
switches whose weights lie in this lattice can produce one from
these starting sets. In fact exact integrality would require
omitting all those multiples before this refinement. This explains
why the real approximation is compatible with a substantial
arithmetic obstruction. The argument does not exclude other
starting sets or different switches.
