# Which congruences alone guarantee a hit?

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

Fix $C>1$, let $n$ tend to infinity through integers, and put $L=\log n$, $R=\log L$ and $H=\lceil L^C\rceil$. Given a residue $a$ modulo $m$, put $g_i=\gcd(m,a+i)$ for $1\le i\le H$. Say a hit is **forced** if some $g_i$ has a divisor strictly between $n$ and $2n$. A forced hit works for every positive lift $y\equiv a\pmod m$. What if the successful position and divisor may depend on the lift?

**Exact threshold.** Put $D=H-1$, and let $r$ be the least odd integer strictly greater than $n/(2D)$. The smallest modulus admitting a residue for which every positive lift has a hit but no hit is forced is exactly
$$
D r(r+2)=\frac{n^2}{4D}+O(n).
$$

Consequently no test based solely on a residue modulo $m\le n$ can certify a hit uniformly over positive lifts. Below the threshold, any union of congruence classes each guaranteeing success can be replaced by direct divisor witnesses, one per class. This applies also at a successful leaf of a finite adaptive congruence test, after splitting the leaf into exact classes modulo the least common multiple of the moduli on its path. The result requires validity for unrestricted positive lifts. A test using location or cancellation in a finite block is outside its scope.

An adversarial reviewer suggested treating two exceptional positions separately and optimizing the parity construction. We give a more general finite criterion first.

## 1. A finite test for all moduli of bounded polynomial size

Fix an integer $k\ge2$ and $0<\delta\le1$, and let $m\le n^{k+1-\delta}$. Define
$$
\alpha=\delta/(2(k+1)),\quad I=\{i:g_i>n^{1-\alpha}\},\qquad
b_p=1+\lfloor(k-1)/(p-1)\rfloor,\quad
M=\prod_{p\le k}p^{b_p},
$$
where products indexed by $p$ use primes. Then $|I|\le k$. Indeed the product of any $k+1$ of the $g_i$ divides their least common multiple times the product of their pairwise gcds, as is seen prime by prime. Each pairwise gcd divides the nonzero position difference. The product is at most $m H^{k(k+1)/2}\le n^{k+1-\delta+o(1)}$, too small for $k+1$ members of $I$.

Write $y=a+mt$. For each of the $M$ residue classes of $t$, and $p\le k$, define
$$
h_p=v_p(m),\quad
j_{ip}=\min\{b_p,(v_p(y+i)-h_p)_+\},\qquad
B_i=g_i\prod_{p\le k} p^{j_{ip}},
$$
taking $v_p(0)=+\infty$. These numbers depend only on $t\bmod M$. They satisfy $B_i\mid y+i$ for every lift in that class.

**Criterion.** Every positive lift has a hit if and only if for every class $t\bmod M$ some $i\in I$ has a divisor of $B_i$ in $(n,2n)$. If this test fails, there are arbitrarily large positive lifts without any hit.

Sufficiency is immediate. For necessity start from a class failing the test. For each $p\le k$ we may change its digits so that no $i\in I$ attains the truncation level $b_p$ and no truncated exponent on $I$ increases. To see this, at depth zero keep the indices $i\in I$ with $p^{h_p}\mid a+i$. At each subsequent digit each remaining index prescribes one of $p$ children to gain one more power, since $m/p^{h_p}$ is a unit. If any child is unused, take it and terminate. Otherwise follow the original digit, losing at least $p-1$ indices. After $b_p-1$ full choices at most $p-1$ indices can remain, so termination occurs by digit $b_p$. Fill unused digits arbitrarily. This proves the assertion, including when $I$ is empty. The resulting $B_i$ on $I$ divide the original ones.

Now choose $t$ uniformly modulo a product of prime powers $p^{a_p}>2n$ for all $p\le2n$, independently by the Chinese remainder theorem. Condition on the digits just fixed and, for each prime $p>k$ up to $2n$ such that $p\le H$ or $p\mid m$, forbid the first digit that would give an extra power at any $i\in I$. At most $k$ digits are forbidden at each such prime. For $p>H$ not dividing $m$ instead require $y\equiv0\pmod p$, so $p$ cannot divide any $y+i$. These last prescriptions are independent of all the others. On $I$ any candidate divisor now divides the modified $B_i$, so no hit is possible there.

To handle the other positions, set
$$
\mathcal S=\{p\le2n:p\le H\text{ or }p\mid m\},\qquad s=1/\log H.
$$
The cost of conditioning on primes in $\mathcal S$ is at most
$$
M\prod_{p\in\mathcal S,\ p>k}(1-k/p)^{-1}=\exp(O_k(\log R)).
$$
Also $\prod_{p\in\mathcal S}(1-p^{s-1})^{-1}=\exp(O_k(\log R))$. Indeed $p^s\le e$ for $p\le H$, the reciprocal prime sum there is $O(\log R)$ by partial summation from the prime number theorem, and the $O_k(L/\log H)$ larger primes dividing $m$ each cost $O(1/H)$ in the logarithm by monotonicity of $p^{s-1}$. Finitely many small primes contribute bounded factors.

For $i\notin I$ a candidate divisor $d$ would require
$$
e'=d/\gcd(d,m)>n^\alpha,
$$
supported on $\mathcal S$. For each possible value of $e'$, the unconditioned probability on these primes is at most $1/e'$, since $p^j\Vert e'$ requires $p^{h_p+j}\mid y+i$. The primes outside $\mathcal S$ have already been excluded independently. A union bound over positions and values gives conditional probability at most
$$
H\exp(O_k(\log R))\, n^{-\alpha s}
\prod_{p\in\mathcal S}(1-p^{s-1})^{-1}=o(1).
$$
Here we used $1/e'\le n^{-\alpha s}(e')^{s-1}$. A good choice exists, and the Chinese remainder theorem yields arbitrarily large positive lifts.

## 2. The least universal refinement

The criterion simplifies. Put
$$
F_k=\prod_{p\le k} p^{b_p-1}.
$$
Every positive lift succeeds if and only if **each** refining residue modulo $mF_k$ has a forced hit with respect to that refined modulus. Indeed if a refining residue has no forced hit, run the digit argument in §1 starting with those $b_p-1$ digits and an arbitrary last digit. Each final extra exponent on $I$ is at most the one encoded in the refining gcd. Thus we obtain a class failing the finite test. This class need only retain the original residue modulo $m$. The reverse implication is immediate.

An adversarial reviewer also gave the following optimality argument. If a fixed integer $F\ge1$ has this property for all $m\le n^k$, then $F_k\mid F$. Suppose $p^e\nmid F$ with $e=b_p-1\ge1$. Partition the integers by the position and value of the first nonzero base-$p$ digit among the first $e$ digits, including one last class with all digits zero. These $1+e(p-1)\le k$ classes have the form $y\equiv c\pmod{p^d}$ with $1\le d\le e$. For each class choose a distinct fixed position $i\equiv-c\pmod{p^d}$ divisible by the prime-to-$p$ part $F'$ of $F$. All positions are in the window for large $n$. Choose distinct primes $r_i\in(n/p^d,2n/p^d)$ for their respective depths by the prime number theorem. Put $m=\prod_i r_i\le n^k$ and impose $a\equiv-i\pmod{r_i}$ for each position. Every lift succeeds by the divisor $r_i p^d$ at its matching position.

Refine by requiring $y\equiv0\pmod{p^{v_p(F)}}$ and $y\equiv1\pmod{F'}$, possible since the $r_i$ exceed $F$ for large $n$. At any chosen position the refining gcd divides $r_i p^{d-1}$. Indeed no other $r_j$ can occur since these primes exceed $H$, no prime of $F'$ occurs, and either the modulus lacks $p^d$ or the prescribed nonzero digit excludes it. This gcd is below $n$. At the other positions the gcd divides $F$. This refinement has no forced hit, a contradiction.

## 3. Proof of the exact threshold

For the lower bound set $\delta=1$. We may take $m\le Dr(r+2)<n^2$ and use §1 with $k=2$. Assume every lift has a hit but none is forced. The only prime in the finite test is 2, with two digits. Write $h=v_2(m)$. There must be two indices in $I$ with $2^h\mid a+i$ prescribing opposite first digits. Otherwise one first digit avoids all extra powers and every $B_i$ on $I$ equals $g_i$.

For either index choose its first digit and the second digit avoiding a further power. The other index has no gain. By the criterion, $2g_i$ has a divisor in $(n,2n)$ not dividing $g_i$. Thus each of the two indices gives a divisor $u_i\mid g_i$ with $n/2<u_i<n$ and $v_2(u_i)=h$, by halving that divisor. Put $z=\gcd(u_1,u_2)$, renumbering the two indices. Then $z\le D$ by the position difference. The quotients $u_1/z,u_2/z$ are coprime odd integers, both exceeding $n/(2z)>1$. They are distinct. Hence $m\ge\operatorname{lcm}(u_1,u_2)\ge z r_z(r_z+2)$, with $r_z$ the least odd integer above $n/(2z)$. For $z=D$ this suffices. For $z<D$ even $n^2/(4z)\ge n^2/(4D)+n^2/(4D^2)$ exceeds $D r(r+2)$ for large $n$.

Conversely, take $m=Dr(r+2)$ and solve
$$
a+1\equiv0\pmod{Dr},\qquad a+H\equiv0\pmod{D(r+2)}.
$$
The moduli have gcd $D$ and the difference is $D$. On every lift $(y+1)/D$ and $(y+H)/D$ differ by one and are divisible by $r$ and $r+2$ respectively. One is even, giving divisor $2Dr$ or $2D(r+2)$ in the required open interval. The two gcds are exactly $Dr,D(r+2)$ since consecutive integers are coprime. Both are below $n$. At any other position the gcd divides $|i-1||H-i|$ since $m$ is the least common multiple of the two endpoint moduli. Thus no hit is forced. This proves the exact threshold.

## 4. What changes in the upper half of the quadratic range?

Location matters. For $6\mid n$ take $m=n/2$ and $x\equiv-1\pmod m$ with $n^2/2\le x\le n^2$. If $x+1<n^2$ then $(x+1)/m$ is an admissible divisor. Otherwise $x+1=n^2$ by divisibility and $3n/2$ works. Thus location alone lets this small modulus certify every start in the indicated class within that range. A reviewer supplied this example.

There is also a limitation with location retained. Any hit $x+i=dc$ with $n<d<2n$ there requires $c>n/4$. The [sparse-window argument](sparse-sieve.md) conditions on $x$ modulo a small product $Q$ and uses cofactors $b_i p$ with $b_i\mid Q$. At starts divisible by $Q$, one has $b_i\mid i$, hence $b_i\le H$. Even if $Q=n^{o(1)}$ grows, there are $n^{2-o(1)}$ such starts in this half. At each of them a successful witness of this form requires $p>n/(4H)$. A product of residual factors with total size at most $n^{1-\delta}$ for any fixed $\delta>0$ is equally insufficient. Neither the lifts in §1 nor the omitted witnesses establish an empty window in the specified finite range.
