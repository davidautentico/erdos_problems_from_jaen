# Connected components in an actual union

David Rosa · 22 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Call a subset of $[n]$ free if it contains no nonconstant arithmetic progression of length $k$. Let $F$ count the free sets, $Z=\sum_{I\text{ free}}3^{|I|}$ and $P_0=Z/F^2$. Thus $P_0$ is the probability that two independent uniform free sets have a free union. Let $\pi(I)=3^{|I|}/Z$ on free sets. This is the law of the union conditional on compatibility.

The [leaf experiment](leaf-pairs.md) concerns potential constraints before drawing two completions. Here we consider only progressions present in the union, with no conditioning on a common leaf. Sections 1 and 3 also work for general finite hypergraphs with edge sizes between 2 and $k$. Section 2 assumes every edge has size $k$.

## 1. An exact expansion and an exponential bound

On any $W\subseteq[n]$ consider the hypergraph of progressions in $W$. Write

* $c(W)$ for the number of ordered pairs of free sets with union exactly $W$,
* $m(W)=\sum_I 3^{|I|}$ over inclusion-maximal free subsets $I$ of $W$,
* $\tau(W)$ for the minimum number of points meeting every progression in $W$.

All definitions include isolated vertices. The empty set has $c=m=1$ and $\tau=0$. Each of $c,m$ is multiplicative over connected components, since the free choices and maximality conditions are componentwise. Set $w(W)=c(W)/m(W)$. Isolated vertices have weight one.

For a free set $I$, put $D(I)=\{v\notin I:I\cup\{v\}\text{ is not free}\}$. Then
$$
\boxed{\displaystyle
 P_0^{-1}
 = \mathbb E_{I\sim\pi}\sum_{B\subseteq D(I)}
 \prod_{C\text{ component of }I\cup B} w(C),\qquad
 w(C)\le \left(1-(2/3)^{k-1}\right)^{\tau(C)}.}
\tag{1}
$$
The identity includes all extensions. In the separate upper bound (2) below one only needs free extensions.

For the identity, $B\subseteq D(I)$ says exactly that $I$ is maximal free in $I\cup B$. Grouping by $W=I\cup B$, the sum multiplied by $Z$ is $\sum_W m(W)w(W)=F^2$. The same identity with each summand multiplied by a function of $W$ gives its unnormalized sum over pairs divided by $Z$.

**Avoidance estimate.** In any hypergraph with no empty edge and with edge sizes at most $h$, a Bernoulli-$p$ set is independent with probability at most $(1-p^h)^\tau$. For $\tau=0$ this is immediate. Otherwise query one edge until the first absent point. This succeeds with probability at most $1-p^h$. Delete constraints containing the absent point and erase the queried positive points from the others. If an empty edge arises, success is impossible. Otherwise any cover of the residual constraints together with the absent point covers the original hypergraph. The residual cover number is therefore at least $\tau-1$. The unqueried bits are still independent. Induction on the number of vertices proves the estimate.

**Weight bound.** For a pair $(X,Y)$ with union $W$ extend $X$ to a maximal free $I$ in $W$. Overcount by allowing every such extension. Once $I$ is fixed, all sites of $B=W\setminus I$ must be in $Y$ alone. The sites of $I$ have three choices each, in $X$ alone, in $Y$ alone or in both. Under uniform such choices the part of $Y$ on $I$ is Bernoulli-$2/3$. For $Y$ to be free this part must avoid every $E\cap I$ for a progression $E$ in $W$. If $B$ is not free there are no such pairs assigned to this $I$. Otherwise all these constraints have sizes between 1 and $k-1$ because $I$ is free. Their covering number $\tau_I(W)$ is at least $\tau(W)$. The avoidance estimate bounds the contribution by $3^{|I|}a^{\tau_I(W)}$, where $a=1-(2/3)^{k-1}$. Summing over maximal sets gives the bound in (1). Before weakening the exponent this proves
$$
 P_0^{-1}\le
 \mathbb E_{I\sim\pi}\sum_{\substack{B\subseteq D(I)\\B\text{ free}}}
 a^{\tau_I(I\cup B)}.
\tag{2}
$$

In a nontrivial component on $s$ sites with maximum degree $d$, there are at least $(s-1)/(k-1)$ edges, by adding intersecting edges starting from one vertex. Thus $w(C)\le a^{(s-1)/((k-1)d)}$. This is exponential in the component size at bounded degree. At unbounded degree the cover number can be a better parameter.

## 2. A sharp identity for disjoint progressions

For $I$ free let $\mathcal B(I)$ consist of sets $B\subseteq D(I)$ for which all progressions of $I\cup B$ are pairwise disjoint. Each such progression contains exactly one point of $B$. Indeed every $v\in B$ already creates a progression in $I\cup\{v\}$, which precludes any further one meeting it. Each single-edge component has
$$
 c=3^k-2^{k+1}+1,\qquad m=k3^{k-1}.
$$
The first count excludes assignments in which either set takes the entire edge. For the second, a maximal free subset omits just one point. If $P_{\rm dis}$ is the probability that the progressions in the union are pairwise disjoint, allowing none, (1) gives
$$
 \frac{P_{\rm dis}}{P_0}
 =\mathbb E_{I\sim\pi}\sum_{B\in\mathcal B(I)}
 \left(\frac{3^k-2^{k+1}+1}{k3^{k-1}}\right)^{|B|}.
$$
Taking only subsets of a largest member gives a lower bound by a single exponential moment. Equality in that lower bound holds for a hypergraph consisting of disjoint edges of size $k$ and isolated sites.

## 3. A complementary inequality for simultaneous switches

For the unrestricted $\sigma$ in the [one-set test](switches.md), one has
$$
 \mathbb E_{I\sim\pi}(1+2/(3k))^{\sigma(I)}\le P_0^{-1}.
\tag{3}
$$
For each $I$ choose a deterministic maximizing family and its blockers. Start with any of the $3^{|I|}$ ordered pairs with union $I$. Choose $j$ sites from the family. For every chosen site require that its blocker occur in just one member of the pair. Then add the chosen site to the other member. Both resulting sets are free, since each progression in the new union has just one added site and includes its blocker. The fraction of starting colorings permitting a fixed choice is $(2/3)^b\ge(2/3)^j$ where $b$ counts distinct blockers.

For any output repeatedly take the lexicographically first progression of its current union and guess its unique added point. Delete it from the pair. Each step offers at most $k$ choices and along a valid reconstruction all progressions disappear exactly when all $j$ sites have been deleted, since each has its own witness inside $I$ plus that site. The successful reconstruction paths in this tree are leaves, even for different values of $j$. Their weights $k^{-j}$ sum to at most one by the prefix inequality, or simply by giving each child a $1/k$ fraction of its parent's mass. The path recovers the original pair and the inserted set. Summing these weights over all outputs gives (3) by the binomial theorem.

In particular, when $-\log_2 P_0=o(r_k(n))$, a compatible union has exponentially small probability of a linear number of simultaneous switches, by Markov's inequality. This is a different law from that of the uniform single set in the one-set test.

## 4. Why the cover estimate alone cannot settle the interval problem

For the full progression hypergraph, the right side of (2) is **always exponentially large** in $r=r_k(n)$ as $n$ tends to infinity. Thus (2) loses too much. We give the obstruction since it also applies to substituting the weight bound directly in (1).

Draw $I$ from $\pi$. The expected number of $v\notin I$ for which $I\cup\{v\}$ is free equals $\mathbb E|I|/3$. Indeed adding such a site multiplies weight by three and gives a free set with a marked member. Hence $\mathbb E|[n]\setminus D(I)|=4\mathbb E|I|/3\le4r/3$. With probability at least $1/2$ at most $3r$ sites are missing from $D(I)$.

Any $S\subseteq[n]$ missing at most $3r$ sites contains a free subset of size $r-o(r)$, uniformly in $S$. To prove it, take an arbitrary maximum free set $A$, put $u=\lfloor\sqrt{nr}\rfloor$ and translate $A$ by a uniform integer from $0$ to $u-1$. The expected loss to missing sites of $S$ inside the interval is at most $3r^2/u=o(r)$ by [Szemerédi's theorem](https://www.erdosproblems.com/142), which gives $r=o(n)$. The right boundary loses at most $r_k(u)=o(r)$ points. For the latter, use the digit product $r\ge r_k(u)r_k(\lfloor n/(2u)\rfloor)$ from [the decision tree note](one-progression.md). The second factor tends to infinity. Some translate therefore retains the claimed number of points.

Apply this to $S=D(I)$. Every subset $B$ of the resulting free set is allowed in (2), and $\tau_I(I\cup B)\le |I|\le r$. Thus its right side is at least
$$
 \tfrac12\,2^{r-o(r)} a^r=2^{(1+\log_2 a-o(1))r}.
$$
The exponent is positive for every $k\ge3$ since $a\ge5/9$. The same lower estimate holds for the expression obtained by replacing $w$ in (1) by its upper bound, since $\tau(I\cup B)\le\tau_I(I\cup B)$. This calculation concerns the **upper estimates**, and gives no lower bound on $P_0^{-1}$.

A next step is to retain the actual residual edge sizes. For example, on $I$ every point of $T=I\cap D(B)$ is forced absent from $Y$ when $B$ is free and $Y$ contains $B$. Delete the residual constraints meeting $T$ and let $t$ be the covering number of those left. The proof of (2) then gives the sharper summand $3^{-|T|}a^t$. One must still sum over the possible extensions. We do not obtain the desired all-scale estimate.
