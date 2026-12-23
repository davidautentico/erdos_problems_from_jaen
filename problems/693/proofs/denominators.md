# Cancellation across reduced denominators in Erdős #693

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

## What the split asks for

For positive integers $z$ write $D_n(z)=\#\{n<d<2n:d\mid z\}$. A hit means $D_n(z)>0$. For $t>0$ put

$$
W(t)=\sum_{1<jt<2}\frac1j,
\qquad c_q(z)=\sum_{1\le b\le q,\ (b,q)=1} e^{2\pi i bz/q},
$$

where $j$ runs over positive integers. Reducing the fractions in the finite Fourier formula for each divisibility indicator gives an exact signed expansion

$$
D_n(z)=\sum_{q<2n}\frac{W(q/n)}q c_q(z).
$$

Indeed $q$ occurs once per reduced numerator for each $d=jq$ in the strict window. Fix any nonincreasing $f:(0,2)\to[0,1]$ which is not constant. Define $L_n(z)$ by inserting $f(q/n)$ in this sum, and $U_n(z)=D_n(z)-L_n(z)$. Thus **every frequency inside either part is already summed with its sign**. This includes hard cutoffs $q\le\alpha n$ with $0<\alpha<2$, and monotone smooth transitions. These parts need not be nonnegative.

For an integer interval $I$ use $L_n(I),U_n(I),D_n(I)$ for the corresponding sums over integers in $I$. Let $\mathcal I$ consist of all intervals of $H$ consecutive integers contained in $[n^2/2,n^2]$. Fix a real $C>0$. Uniformly for integers $1\le H\le(\log n)^C$ and $n$ sufficiently large depending on $f,C$, there exists $I\in\mathcal I$ with

$$
L_n(I)\ge B_n,\qquad U_n(I)\le-B_n,\qquad D_n(I)\le(\log n)^{C+5},
\quad B_n=\exp\left(\frac{\log n}{100\log\log n}\right).
\tag{1}
$$

Moreover $\min_{I\in\mathcal I} L_n(I)\le C_0 H$ for an absolute constant $C_0$. Thus the sum of the two separate minima is negative. A proof of positivity by uniform lower bounds for the parts separately cannot work at **any fixed polylogarithmic length**. This does not rule out a coupled estimate on the same interval. In particular (1) does not give a gap of length $H$.

## 1. Coefficients in divisor coordinates

The Ramanujan sum identity $c_q(z)=\sum_{d\mid(q,z)}d\mu(q/d)$ follows by Möbius inversion of $\sum_{q\mid m}c_q(z)=m\mathbf1_{m\mid z}$. Hence

$$
L_n(z)=\sum_{d\mid z}K(d/n),\qquad
K(t)=\sum_{rt<2}\frac{\mu(r)}r f(rt) W(rt).
$$

In particular $|L_n(z)|\ll \tau(z)\log(2n)$ since $W$ is bounded, and $K(t)=0$ for $t\ge2$. Replacing $f$ by 1 gives exactly $\mathbf1_{1<t<2}$ by expanding $W$ and summing $\sum_{r\mid j}\mu(r)$.

We need a bound at small $t$ that is summable along separated scales. Here are details, including the discontinuities of $W$. Write $X=1/t$ and $Y=X/(\log X)^4$. On $r\le Y$, harmonic sum comparison gives $W(r/X)=\log 2+O(r/X)$ even with strict endpoints, giving total error $O(Y/X)$. The classical prime number theorem estimate for the Möbius sum gives

$$
\sum_{r\le y}\mu(r)\ll_A y/(\log y)^A,
\qquad \sum_{r\le y}\mu(r)/r\ll_A (\log y)^{-A}
$$

for any fixed $A>0$, the second by partial summation with a larger exponent and $\sum_{r\ge1}\mu(r)/r=0$. See [the Mertens function estimate in the introduction of Kühn, Robles and Roy](https://webpages.charlotte.edu/aroy15/image/krr-class.pdf). For $r\le Y$, multiplying by the monotone $f(r/X)$ does not automatically preserve cancellation from the start. We will track its variation there. For $r>Y$, $W$ restricted to $[Y/X,2)$ has variation $O(\log\log X)$, by summing the variations $2/j$ of its individual steps for $j\le2X/Y$. Partial summation with $A=4$ therefore bounds the tail by $O((\log X)^{-2})$.

For the first part, sum by parts against the partial sums of $\mu(r)/r$. Group the differences $f(rt)-f((r+1)t)$ for integers $r<\lfloor Y\rfloor$ by $2^j\le r<2^{j+1}$. Including the endpoint term gives

$$
|K(t)|\ll (\log X)^{-2}
+\sum_{j\ge0,\ 2^j\le Y}
\frac{f(2^jt)-f(2^{j+1}t)}{(1+j)^2}.
$$

Consequently for any finite list $0<t_1<\cdots<t_s\le u$ with consecutive ratios at least two,

$$
\sum_i |K(t_i)|=o_f(1)\quad (u\to0),\tag{2}
$$

uniformly in the length. The first terms sum to $O(1/\log(1/u))$. For each $j$ the variation intervals have disjoint interiors and lie below $2/(\log(1/u))^4$. Their total drop is at most the drop of $f$ from its right limit at zero to this endpoint, which tends to zero. This also handles functions that are never constant near zero.

## 2. Selecting two factor ranges

We claim that there are two disjoint compact intervals $J_1,J_2$ of positive length in $(0,\infty)$ and a constant $c>0$ such that

* For $t_i\in J_i$, the product $t_1t_2$ lies strictly between $1/2$ and $1$.
* Both intervals avoid $[1,2]$, and $K(t_1)+K(t_2)\ge c$.

If $f$ is nonconstant on $(1/\sqrt2,2)$, there is some $t\in(1/\sqrt2,1)$ for which $f(t)>f(2t)$, with the strict inequality uniform on a neighborhood. Indeed the open intervals $(v,2v)$ for $1/\sqrt2<v<1$ overlap pairwise and cover $(1/\sqrt2,2)$. One of them contains two interior points of different values, and all nearby intervals contain those same points. On this range $K(t)=(f(t)-f(2t))/2$, by the strict window. Take both intervals disjointly in that neighborhood.

Otherwise subtract the constant value on $(1/\sqrt2,2)$ from $f$. This has no effect on $K$ outside $[1,2]$. Call the remaining function $g$ and let $b=\sup\{t:g(t)>0\}$. Then $0<b\le1/\sqrt2$. Take $J_1$ strictly inside $(b/2,\min(b,1/2))$. Here $K(t)=g(t)W(t)$ is bounded below by a positive constant, since $g$ is nonincreasing and $(1/t,2/t)$ contains an integer of bounded size. Around an interior point $v$ of $J_1$ choose a number $w>2$ with $1/2<vw<1$, possible since $v<1/2$. Shrinking $J_1$ and taking $J_2$ near $w$ gives the claim.

## 3. A large contribution at a single integer

Write $P=(\log n)^3$, $j=\lfloor\log n/(32\log\log n)\rfloor$, $Z=\binom{2j}{j}$. Choose $2j$ distinct primes in some subinterval of $[P,2P]$ of relative width at most $1/j^2$. There are enough primes since $P/\log P\gg j^3$ with ratio tending to infinity. Partition into $\lceil j^2\rceil$ equal intervals and apply the prime number theorem on the whole dyadic range.

Let $A$ be their product, so $A=n^{3/16+o(1)}$. If $a\mid A$ has exactly $j$ prime factors, then $a/\sqrt A=1+O(1/j)$ uniformly. For $i=1,2$ choose a prime $p_i$ in $(n/\sqrt A)J_i'$, where $J_i'$ is a fixed compact subinterval of positive length strictly inside $J_i$. Then $z=Ap_1p_2$ satisfies $z/n^2\in J_1 J_2$, a fixed compact subinterval of $(1/2,1)$.

All $Z$ central divisors $a$ give $p_i a/n\in J_i$ for both $i$ and large $n$. Higher layers (more than $j$ prime factors) give $p_i a>2n$, and divisors containing both large primes exceed $2n$. Lower layers give $p_i a/n\ll1/P$. Every divisor of $A$ alone is $o(n)$. Thus $D_n(z)=0$.

For each of the three families $a,p_1a,p_2a$ of small divisors just described, group by the number of primes in $a$. Each layer has at most $Z$ terms. Choose a representative maximizing $|K(d/n)|$ per layer. Successive ratios of the arguments are at least $P/(1+1/j^2)^{2j}>2$, and the largest tends to zero. By (2) all small divisors together contribute $o(Z)$ in absolute value. Thus

$$
L_n(z)\ge cZ-o(Z),\qquad U_n(z)=-L_n(z).
$$

## 4. Controlling the neighboring integers

Put $Y=n^2/A$. The two prime intervals give $\gg_f Y/(\log n)^2$ distinct integers $v=p_1p_2\le Y$ by the prime number theorem and disjointness. For any integer $1\le s<H$, count divisors of $Av+s$ up to $2n$, allowing all $1\le v\le Y$. Each congruence $Av\equiv-s\pmod d$ requires $(A,d)\mid s$ and then has at most $Y(A,d)/d+1$ solutions. Pairing divisors about the square root gives

$$
\sum_{v\le Y}\tau(Av+s)
\ll n+Y\log(2n)\sum_{g\mid(A,s)}1.
$$

Indeed for $d=gm$ with $(A,d)=g$ the weight $(A,d)/d$ is $1/m$. Summing over $s$ costs at most $H\sum_{g\mid A}1/g\ll H$ in the last factor, since the primes of $A$ are at least $P$ and $j/P=o(1)$. As $Y\gg n$, some candidate $z$ has

$$
\sum_{1\le s<H}\tau(z+s)\ll_f H(\log n)^3.
$$

Consequently on $I=[z,z+H-1]$ the off-center terms in both parts total $O_f(H(\log n)^4)$ in absolute value. The interval stays inside the required range. Since $\log Z\sim (\log 2)\log n/(16\log\log n)$, the center dominates. This proves (1).

Finally, the average of $L_n(z)$ over any interval of length $\asymp n^2$ is $O(1)$. The $q=1$ term is bounded, and for $q>1$ summing $c_q$ by the divisor formula gives error at most $\sum_{d\mid q}d$, as the main term vanishes. After weighting, the total error before averaging is $O(\sum_{q\le2n}\sum_{d\mid q}1/d)=O(n)$. Average the $H$ shifts over allowed starts to see that some $L_n(I)\le O(H)$. This establishes the assertion on separate minima.
