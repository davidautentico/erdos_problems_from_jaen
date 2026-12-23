# The cost of forcing approximate divisibility by labels

David Rosa · AI-assisted research with OpenAI Codex · 23 December 2026

This note bounds the cost of the pigeonhole step in the [long-gap construction](abundance.md). For $0<\eta<1/2$ let $C_\eta(a)$ be the minimum number of labels for all nonnegative integers such that equal labels imply a difference within $\eta a$ of a multiple of each $1\le q\le a$. Residues modulo $\mathrm{lcm}(1,\ldots,a)$ suffice, so the minimum exists.

For each fixed integer $h\ge0$, as $a\to\infty$ through integers,

$$
\log C_\eta(a)\gg_{h,\eta}
\frac{a}{\log a}\prod_{i=3}^{h+2}\log_i a. \tag{1}
$$

The empty product is one. The lower bound even holds if only the moduli $a/2<q\le a$ matter. In particular for $\eta=1/16$, the upper bound in section 5 of the companion note and (1) with $h=m-2$ put the logarithmic cost between constant multiples of

$$
\frac a{\log a}\prod_{i=3}^m\log_i a
\quad\text{and}\quad
\frac a{\log a}\left(\prod_{i=3}^{m-1}\log_i a\right)(\log_m a)^{1+\rho}
$$

for any fixed $m\ge4$ and $\rho>0$. This constrains arguments using the total label count as the scale budget. It does not bound the earliest good difference, nor does it bound the gaps from above.

## Proof by packing

For a real $u$ let $\|u\|_q$ denote the distance to $q\mathbb Z$. Fix $1/2\le\alpha<1$. We build a finite set of nonnegative integers such that for every distinct pair $x,y$ some integer $\alpha a<q\le a$ has $\|x-y\|_q>\eta a$. Call this a packing. Each point needs its own label. Let $B_{\eta,\alpha}(a)$ be the logarithm of the maximum packing size. The maximum exists by the finite residue bound above. The goal is (1) for $B_{\eta,\alpha}$, with constants also depending on $\alpha$.

For $h=0$ take $c=(1+\max(\alpha,2\eta))/2$. At each prime $ca<p\le a$ independently prescribe the residue 0 or $\lfloor p/2\rfloor$. The Chinese remainder theorem realizes every word. A differing coordinate separates two words for large $a$. By the prime number theorem the logarithm of the number of words is $\gg_{\eta,\alpha} a/\log a$.

For the induction step assume the assertion at $h$ for every fixed tolerance below $1/2$ and every fixed $\alpha$ in the indicated range. Choose $\eta<\eta'<1/2$. Let $T=\lfloor(\log a)/10\rfloor$ and $L=\mathrm{lcm}(1,\ldots,T)$. By the prime number theorem in the form $\log L\sim T$, we have $L\le a^{1/5}$ eventually. For each prime $p$ with

$$
\exp(\sqrt{\log_2 a})\le t_p=\lfloor a/p\rfloor\le T
$$

take a maximum packing at level $t_p$ with tolerance $\eta'$ and cutoff $\alpha'$ strictly between $\alpha$ and 1. This margin ensures that a separating child modulus $r$ satisfies $r>\alpha't_p>\alpha a/p$ for sufficiently large $a$, uniformly because $t_p\to\infty$. Thus $\alpha a<pr\le a$.

Choose one child point $y_p$ per prime. Encode the tuple by $x=Lz$, where $z$ is a nonnegative integer satisfying

$$
z\equiv\left\lfloor p y_p/L+1/2\right\rfloor\pmod p
$$

simultaneously for all the primes. These congruences are compatible by the Chinese remainder theorem. Modulo $L$, the real number $x/p$ differs from $y_p$ by at most $L/(2p)$. If two tuples differ at $p$, choose a separating child modulus $r$. Since $r\mid L$, their encodings satisfy

$$
\|x-x'\|_{pr}=p\|x/p-x'/p\|_r
> p\eta't_p-L>\eta a
$$

for all large $a$, using $pt_p>a-p$, $p=o(a)$ and $L=o(a)$. In particular the encoding is injective. This proves

$$
B_{\eta,\alpha}(a)\ge\sum_p B_{\eta',\alpha'}(t_p).
$$

For the sum restrict to integers $j$ with
$2^j\ge 2\exp(\sqrt{\log_2 a})$ and $2^{j+1}\le T$. There are $\gg a/(2^j\log a)$ primes in $(a/2^{j+1},a/2^j]$ by the prime number theorem, uniformly as all endpoints tend to infinity. They have $2^j\le t_p<2^{j+1}$. On this range $\log_2 t_p\ge(\log_3 a)/2$ and hence $\log_i t_p\gg_h\log_{i+1} a$ for every fixed $3\le i\le h+2$. Applying induction and summing gives

$$
B_{\eta,\alpha}(a)\gg_{h,\eta,\alpha}
\frac{a}{\log a}\left(\prod_{i=4}^{h+3}\log_i a\right)
\sum_j\frac1{j+1}.
$$

The harmonic sum is $\gg\log_3 a$ because the endpoints for $j$ have orders $\sqrt{\log_2 a}$ and $\log_2 a$. This proves the next induction step. Taking $\alpha=1/2$ proves (1).
