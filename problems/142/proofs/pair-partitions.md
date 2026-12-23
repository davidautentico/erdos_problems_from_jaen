# Repeated steps and free counts on arithmetic partitions

David Rosa · 23 December 2026 · AI-assisted research with Codex

Fix $k\ge3$. Let $F(T)$ count subsets of $T\subseteq[n]$ free of nonconstant $k$-term arithmetic progressions, $F=F([n])$ and $H(m)=\log_2 F([m])$. Sample a uniform free $X$ and hide each site independently with probability $0<p<1$. Use the [isolated pairs](hidden-pairs.md) of the conditional problem after fixing visible bits and removing forced zeros. Count a component of size two once in $J_d$ if it carries an original progression of step $d$. Logarithms are binary unless specified.

## 1. A finite bound on all crossing pairs

Let $\mathcal P$ be a partition of $[n]$. Write $J(\mathcal P)$ for the number of isolated pairs meeting two different parts. Put $K=\binom k2$ and
$$
 A(\mathcal P)=\log_2\left(\prod_{T\in\mathcal P} F(T)/F\right).
$$
For all $n$,
$$
 \boxed{\quad \mathbb E\left(1+\frac1{3Kp^2}\right)^{J(\mathcal P)}
 \le 2^{A(\mathcal P)} .\quad} \tag{1}
$$
In particular for a partition into progressions the cost is exactly $\sum_T H(|T|)-H(n)$. The factor $p^{-2}$ uses the random mask. Merely allowing a fourth filling at a fixed mask would give only $(4/3)^{J(\mathcal P)}$ inside the expectation.

**Proof.** Mark any $j$ crossing isolated pairs and change their words to $11$, giving a set $W$. Every progression in $W$ contains both endpoints of exactly one marked pair and no other marked sites. Indeed it gives a surviving constraint, since visible zeros and sites forced to zero are unchanged. It must meet a changed site since $X$ is free. The only possible constraint meeting that site is the two-site component itself, possibly with several labels. Conversely each marked pair produces at least one progression in $W$, because all the other terms of a label were visible ones. Thus $W$ is free within each part.

For fixed $W$ take the first progression still on its list, choose two of its sites as a marked pair in at most $K$ ways and remove all progressions containing that pair from the list. Repeat to exhaustion. Each possible originating marking has a branch of exactly $j$ choices in this tree. Different markings give different terminal branches. The sum of $K^{-j}$ over possible markings, including different sizes, is at most one by splitting mass among at most $K$ children at each node.

For each marking the original $X$ has at most $3^j$ possible words on the marked sites and is otherwise determined. For each of these inputs the mask probability of realizing this marking is at most $p^{2j}$ since all marked sites must be hidden. Thus after expanding the left side of (1) and multiplying by $F$, each $W$ contributes at most one. This includes the empty marking. Summing proves (1).

**Sharpness.** At $n=k$ with the singleton partition the only progression gives a pair precisely when two sites are hidden and the others are visible ones. This has probability $3Kp^2(1-p)^{k-2}/F$. Thus the left side in (1) is $1+(1-p)^{k-2}/F$ and the right side is $1+1/F$. Letting $p$ decrease to zero proves that the coefficient $1/(3K)$ of $p^{-2}$ cannot be increased uniformly.

## 2. Simultaneous arithmetic restrictions

Take $2\le q\le n$ with $\gcd(q,(k-1)!)=1$. Let $\mathcal P_q$ be the residue classes modulo $q$, $J_q^{\rm cut}=J(\mathcal P_q)$ and
$$
 A_q=(q-r)H(m)+rH(m+1)-H(n),\qquad n=qm+r,\quad 0\le r<q.
$$
Write $b_p=\log_2(1+1/(3Kp^2))$. For each $q$ we have
$$
 \max_{d:q\nmid d} J_d\le J_q^{\rm cut},\qquad
 \sum_{d:q\nmid d}J_d\le (k-1) J_q^{\rm cut},\qquad
 \Pr(J_q^{\rm cut}\ge j)\le\frac{2^{A_q}-1}{2^{b_p j}-1}\quad(j\ge1).
 \tag{2}
$$
An empty maximum is zero. Indeed two terms at distance $id$ with $1\le i<k$ are in different classes whenever $q\nmid d$. A pair at distance $s$ has at most $k-1$ distinct step labels since $s=id$ for some $1\le i<k$. The probability bound follows by subtracting one in (1). In particular there is no union factor for the number of steps.

For any nonempty finite collection $\mathcal Q$ of these moduli and $B>0$, except with probability at most $n^{-B}$,
$$
 b_p J_d\le A_q+B\log_2 n+\log_2|\mathcal Q|
 \qquad(q\in\mathcal Q,\ q\nmid d)
 \tag{3}
$$
simultaneously, by Markov in (1). Consequently every step occurring at least $j$ times must be a multiple of the least common multiple of the moduli with $A_q<b_p j-B\log_2 n-\log_2|\mathcal Q|$. If that least common multiple exceeds $(n-1)/(k-1)$, there is no such step on this event. For $p=n^{-a}$ one has $b_p=2a\log_2 n+O_k(1)$. This allows different entropy costs and lengths for different steps. It does not show that sufficiently many moduli are cheap.

## 3. A finer comparison using one residue class

Fix $q$ as above and one class $V$ of size $m_V$. For a free exterior $U\subseteq[n]\setminus V$, let $A_U$ consist of sites of $V$ individually insertable into $U$. For $y\in V\setminus A_U$ let $\mathcal W_U(y)$ list the progressions in $U\cup\{y\}$. Define $B_U$ to consist of those $y$ for which all these witnesses have a common term other than $y$. Let $B_{U,d}\subseteq B_U$ require also that some witness has step $d$.

Every progression touching $V$ lies inside $V$ or uses just one of its sites, by the coprimality assumption. Thus the exact number of completions of $U$ is $F(A_U)$, with $V$ affinely identified with $[m_V]$. For any rule $B(U)\subseteq B_U$ put
$$
 L_j(V,B)=\frac1F\sum_{U\ {\rm free}}
 \sum_{\substack{Z\subseteq A_U\cup B(U)\\ Z\ {\rm free}\\ |Z\cap B(U)|=j}}1 .
$$
Here and below the outer sum is over free exteriors. In particular $L_0(V,B)=1$.

Let $T_V$ count isolated pairs with just one site in $V$, and $T_{V,d}$ those carrying step $d$. For every integer $j\ge1$,
$$
\begin{aligned}
 \mathbb E\binom{T_V}j &\le [3(k-1)p^2]^j L_j(V,B_U),\\
 \mathbb E\binom{T_{V,d}}j &\le [3(k-1)p^2]^j L_j(V,B_{U,d}).
\end{aligned} \tag{4}
$$
The second argument on the right denotes the indicated rule in $U$. These counts only restore the sites with the stated witnesses. They can be smaller than the cost of dropping all crossing constraints.

**Proof.** Mark $j$ of the indicated isolated pairs, writing $y\in V$ and $x\notin V$ for their endpoints. Conditional on the mask and visible bits, the three allowed words are independent and uniform across the marked components. Thus in expectation we may require all $x$ present and all $y$ absent at cost a factor $3^j$. The choice of eligible markings uses only visible bits and the mask.

For those oriented inputs set $U=X\setminus V$. Fill all the $y$ to obtain $Z$ inside $V$, leaving $U$ unchanged. Each progression created contains both endpoints of one marked pair, by Section 1. Hence $Z$ is free in $V$. At each $y$ the original label has all remaining sites in $U$ and every witness in $U\cup\{y\}$ uses $x$, since the filling with $y$ alone on that pair would have been free. Thus $y$ is in the required $B(U)$. All originally occupied sites inside $V$ lie in $A_U$, so $Z\cap B(U)$ is exactly the set of inserted sites.

Given $U,Z$, remove those sites to recover $X$. For each inserted $y$, its partner is among the $k-1$ other sites of the first witness in $\mathcal W_U(y)$. Each valid choice requires $2j$ distinct hidden sites, so its mask mass is at most $p^{2j}$. Summing gives (4).

For the aggregate version sum (4) with weights $[3(k-1)p^2]^{-j}$ and include $j=0$ to get
$$
 \mathbb E(1+1/(3(k-1)p^2))^{T_V}
 \le \frac{\sum_U F(A_U\cup B_U)}F
 \le \frac{F([m_V])F([n]\setminus V)}F .
 \tag{5}
$$
For each $y\in B_U$ its common witness term shows that at most $k-1$ steps can occur by the same distance argument. Thus $\sum_d L_j(V,B_{U,d})\le (k-1)L_j(V,B_U)$ for $j\ge1$, by inspecting any inserted site. For $q\nmid d$ every pair counted by $J_d$ meets exactly two classes, so $\sum_{V\in\mathcal P_q}T_{V,d}=2J_d$. The comparisons use the full distribution of free exteriors, each weighted by its allowed completions.

## 4. A criterion at a fixed repetition threshold

Write $N_{q,V}=\sum_U F(A_U\cup B_U)/F$. For positive integers $t,j$ with $j\le\lceil 2t/q\rceil$ write $2t=qf+r$, $0\le r<q$. Then
$$
 \Pr(\max_{d:q\nmid d}J_d\ge t)
 \le
 \frac{[3(k-1)p^2]^j}{(q-r)\binom fj+r\binom{f+1}j}
 \sum_{V\in\mathcal P_q} L_j(V,B_U).
 \tag{6}
$$
Indeed the event gives $\sum_V T_V\ge 2t$. With that constraint $\sum_V\binom{T_V}j$ is at least the displayed denominator by discrete convexity, since balancing integer counts cannot increase the sum. Apply (4) and Markov. This compares a repetition probability to counts on smaller intervals even when $A_q$ is large. In (6) one can replace each coefficient by $N_{q,V}-1$ by summing all positive orders. For $q>2t$ this method has only order one available and the denominator is $2t$. Alternatively (2) applies directly to the whole partition.

The previous [restriction theorem](hidden-pairs.md) needs bounded repetition at each fixed $a\in(0,1/2)$ on at least a polynomial fraction of samples. For example, for each such $a$ it would suffice to find fixed $t,C>0$ with $t$ integral and, for every sufficiently large $n$, deterministic moduli whose least common multiple exceeds $(n-1)/(k-1)$ for which the sum of the right sides of (2) at $j=t$ or (6), choosing either per modulus, is at most $1-n^{-C}$ at that threshold. There is no proof here of that inequality. Large entropy drops can make the partition bound ineffective. The [conditional repetition estimate](pair-repetition.md) gives a separate way to test the small probability directly. Neither the exceptional lengths nor the explicit formula in Erdős #142 are settled.
