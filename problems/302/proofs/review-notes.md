# Four checks for the reviewers of Erdős 302

David Rosa · 22 December 2026 · Prepared with OpenAI Codex (GPT-6)

The [prime progression comparison](combined.md) addresses the fifth question, [k3awka](https://erdosproblemaday.com/submission/k3awka).

## Separator size at 10,000 vertices

For [5zybhb](https://erdosproblemaday.com/submission/5zybhb), see [the separator proof](boundary.md).
Run `python3 code/separator_example.py` from the problem directory.
Take $N=10000$, component cap $K=100$, $m=\lfloor\log_2 K\rfloor=6$,
$r=\lfloor m^{249/250}\rfloor=5$, $R=32$.
In increasing $(v,u,d)$ order generate $d(uv,u(u+v),v(u+v))$ with
$1\le u<v$, $\gcd(u,v)=1$ and $dv(u+v)\le N$.

* Summing $\lfloor N/(v(u+v))\rfloor$ gives 15,547 triples, including 3,264 with $v>32$.
* Visit the three pairs of each tail triple in lexicographic order. Of 9,792 distinct pairs, 1,500 have both endpoints still unmarked when visited. Mark both each time, obtaining 3,000 vertices.
* In increasing order unmark a vertex if all its tail neighbors are still marked. This removes 830 marks. Every tail pair still has a mark, hence every tail triple has at least two.
* Join remaining vertices if they occur together in any original triple. Only one component exceeds the cap, with 997 vertices. Repeatedly split oversized components at a maximum-degree vertex, taking the least vertex in ties. This adds 192 marks.

Thus $|S|=3000-830+192=2362$. The remaining 7,638 vertices form 5,151 components, including 4,789 singletons, with maximum size 97. The script compares the set against the original implementation. This example tests the construction only. It neither enumerates all boundary assignments nor establishes the asymptotic sieve estimate.

## Which exponent changes

For [kh2gmh](https://erdosproblemaday.com/submission/kh2gmh), use Khanukov's
[pinned Theorem 1.1, item 2, equation (1.3)](https://github.com/khanukov/erdos302/blob/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density/erdos302_limit_density.tex#L99-L113)
on p. 2 and [Theorem 5.2 and Corollary 5.3](https://github.com/khanukov/erdos302/blob/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density/erdos302_limit_density.tex#L889-L950)
on p. 12 (pages in a local Tectonic 0.17.0 build of that source).
For all sufficiently large integer $R$, uniformly in $N$, his upper bound on
$(f_R(N)-f(N))/N$ is $O((\log R)^{-1/1000})$.

In [Removing large triples](rate.md#removing-large-triples) the exceptional vertices cost $O(r^{-0.0069})$ and surviving triples cost $O(r^{-0.0092})$. Take $r=\lfloor\log_2 R\rfloor$. Since $f_R\le f_{2^r}$, the same comparison has exponent $0.0069$. Taking limits also bounds $\alpha_R-\alpha$.
In [Passing to the full density](rate.md#passing-to-the-full-density), $n=\lceil\log_2 N\rceil$ and $r=\lfloor n^{0.99}\rfloor$ give $0.99\cdot0.0069=0.006831>1/150$. The other error decays at least as fast as $n^{-0.01}$. This yields the separate exponent $1/150$ for $|f(N)/N-\alpha|$.

## Exact close-divisor input

For [42ts33](https://erdosproblemaday.com/submission/42ts33), the application is in [section 3](components.md#3-escape-from-bounded-components). The truncation lower bound in section 2 uses a different prime progression argument.

[Maier and Tenenbaum, Theorem 1, p. 122](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46612/222_2005_Article_BF01388495.pdf#page=2)
implies that for each fixed $\epsilon>0$, except for $o(X)$ integers $2\le n\le X$,
$$
\min_{a,b\mid n,\ a<b}\log(b/a)\le (\log n)^{1-\log 3+\epsilon}.
$$
Indeed take their diverging function to be $(\log\log n)^{1/4}$ for large $n$. Choose $0<\epsilon<\log 3-1$. The bound tends to zero, so for each fixed $\eta>0$ almost every integer has two divisors $a<b<(1+\eta)a$. We only need $\eta=1$ here.

For fixed $P$, remove the entire $P$-smooth part $s$ of $n$. For each $s\le M$ the exceptional remainders contribute $o(X)$, even counting all exceptions through $X/s$. Larger $s$ cost at most $X\sum_{s>M,\ s\text{ is }P\text{-smooth}}1/s=o_M(1)X$ by the finite Euler product. First let $X$ grow, then $M$. The finite cutoff in section 3 comes from the subsequent zeta-distribution argument. No uniformity for growing $P$ is imported.

## The one-round obstruction

For [e6exv3](https://erdosproblemaday.com/submission/e6exv3), use the order in [local.md](local.md). Take $E_d=d(2,3,6)$, $3\nmid d$, $6d\le N$. Comparing entries shows that only a doubling or halving of the dilation can connect two such edges. Earlier neighbors therefore form a chain going down by halves.

At $N\ge24$, adding $E_2=(4,6,12)$ to $E_1=(2,3,6)$ costs zero extra omissions since 6 covers both. Adding $E_4=(8,12,24)$ costs one more since $E_1$ and $E_4$ are disjoint and $6,12$ suffice. After division by $d$ the one visible predecessor in each case is $(1,3/2,3)$. A single round cannot see the predecessor's other neighbors. This restriction excludes access to the actual dilation.

For $i=\nu_2(d)$ the cover increases from $\lceil i/2\rceil$ to $\lceil(i+1)/2\rceil$ by alternating edges. Each valuation $i$ has density $(1/6)(2/3)2^{-i-1}$ per ambient vertex by counting residues modulo $3\cdot2^{i+1}$. The tail $i\ge h$ costs at most $2^{-h}/6$ in density. Summing even valuations gives
$$
\frac19(1/2+1/8+1/32+\cdots)=\frac19\frac{1/2}{1-1/4}=\frac2{27}.
$$
One round certifies $i=0$, of density $1/18$. In the indistinguishable class $i\ge1$, the losses have density $2/27-1/18=1/54$ and the zero increments have density $1/9-2/27=1/27$. Thus even the better binary choice misses $1/54$ in density. The three-valued test abstains on this class.
