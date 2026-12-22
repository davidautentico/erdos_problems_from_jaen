# What changes when two sets reach the same leaf?

This experiment accompanies the [union inequality](union.md). Let $X,Y$ be independent uniform progression-free sets. Run the [same deterministic decision tree](one-progression.md) on each, with threshold $L$. Let $B$ be the event that both reach the same leaf, and $C$ the event that their union is progression-free.

For leaf $T$, let $b_T$ count the points fixed present, and let $Z_T(t)$ count valid completions by the number of **free** sites selected. Write $a_T=Z_T(1)$ and $z_T=Z_T(3)$. Then
$$
F^2\Pr(B)=\sum_T a_T^2,\qquad
F^2\Pr(B\cap C)=\sum_T z_T,\qquad
F^2\Pr(C)=\sum_T 3^{b_T}z_T.
$$

The first identity counts arbitrary pairs within each leaf. For the second, a valid union of the free coordinates can be split three ways per selected site. The fixed positive coordinates must be present in both sets. For the last identity instead classify the union by its leaf. Every positive pin of the union now also admits three choices. Its two constituent sets may follow different paths in the tree.

By the positive-answer count in Section 2 of the decision-tree argument, $b_T=O_k(r/\sqrt L)$ uniformly. Cauchy–Schwarz gives $\Pr(B)\ge 1/(\#\text{leaves})$. Consequently the difference
$$
-\log_2\Pr(C\mid B)+\log_2\Pr(C)
=\log_2\frac{\Pr(C)}{\Pr(B\cap C)}+\log_2\Pr(B)
$$
has absolute value $O_k(r\log(2L)/\sqrt L)$. For any $L\to\infty$, conditioning on a common leaf does not change the union criterion in Section 3 of the union proof. The conditional leaf probabilities are proportional to $a_T^2$, not $a_T$.

## Isolating one possible obstruction for triples

Remove duplicate constraints and supersets containing smaller constraints. If a remaining edge meets no other remaining edge, its sites can be treated separately. Suppose there are $u$ such pairs and $v$ such triples, and the remaining polynomial is $R_T$. Then
$$
a_T=3^u7^v R_T(1),\qquad z_T=7^u37^v R_T(3).
$$
Ignoring union conflicts only on the isolated edges replaces $z_T$ in the middle identity by $3^{2u}7^{2v}R_T(3)$. Supersets discarded in the initial simplification are not reinstated. This is a relaxation of the union test only. It keeps the original sampling distribution unchanged. In particular the difference between the two logarithmic losses is computed **after** summing over leaves. It is not the average of the individual log losses.

The finite checks use exact integer counts with logarithms and final ratios evaluated numerically. They cannot establish that the conditional probability has a sublinear negative logarithm.

## Exact finite experiments

For triples, the table below shows $-\log_2\Pr(C\mid B)$ in bits and the same quantity after relaxing isolated constraints. Counts are integers and displayed logarithms are rounded.

| n | L | Full test | Relaxed test | Reduction |
| ---: | ---: | ---: | ---: | ---: |
| 48 | 2 | 3.574441 | 3.563086 | 0.011355 |
| 48 | 3 | 5.329443 | 5.329084 | 0.000359 |
| 56 | 2 | 3.834939 | 3.800414 | 0.034524 |
| 56 | 3 | 6.371351 | 6.371048 | 0.000303 |
| 56 | 4 | 8.881414 | 8.881413 | 0.000001 |

At these sizes and thresholds the loss persists when isolated constraints are ignored. The separated-block example attains the sharp inequality, but this experiment points to interacting constraints as the larger contribution in the sampled range of sizes. Fixed thresholds do not test the limiting statement with growing $L$.

The [complete pair table](../code/leaf_pairs.txt) and [isolated-edge table](../code/leaf_obstructions.txt) include further sizes. Both programs reconstruct the original size, maximum and weighted counts from residual instances and check them against the earlier independent enumeration. They aggregate over all leaves of the specified trees without Monte Carlo sampling.

## Components with several constraints

After the same simplification, connect two free points when a remaining constraint contains both. The partition polynomial factors over the connected components. For a component with polynomial $R$, the weight of compatible pairs is $R(3)$. Replacing this by $R(1)^2$ drops its union test while retaining both individual restrictions. The [component table](../code/components.txt) does this simultaneously on all components having at most the specified number of vertices. The three-vertex cutoff also covers two or three pair constraints on the same three sites, unlike the isolated-edge test.

At n=48 the conditional losses at thresholds 2, 3 and 4 fall from 3.574, 5.329 and 8.228 bits to 2.348, 5.273 and 8.228 bits when the cutoff is 16. The threshold-2 result varies substantially with n. At n=50 it falls from 3.466 to 0.713 bits. These observations cannot justify extrapolation to growing thresholds or a limit in n.

## Discarding all conditions imposed by pins

There is a different experiment on the same leaves. Take the set $S_T$ of all free coordinates and the polynomial $A_T(t)$ of the progressions wholly inside $S_T$. This includes full progressions which became redundant in the original residual hypergraph. Ignore every condition involving a positive pin, in the individual sets as well as in their union. Repeated masks count once per leaf. The weights on leaves are now proportional to $A_T(1)^2$. The new loss is
$$
 \log_2\frac{\sum_T A_T(1)^2}{\sum_T A_T(3)}.
$$
This differs from the original common-leaf experiment. It still approximates the unconditional loss to within $o(r)$ for any threshold tending to infinity. Indeed, with $N$ leaves and $b=\max_T b_T$,
$$
 F^2/N\le\sum_T A_T(1)^2\le NF^2,\qquad
 3^{-b}Z_n(3)\le\sum_T A_T(3)\le NZ_n(3).
$$
For the lower bounds use $A_T(t)\ge Z_T(t)$, Cauchy–Schwarz and the identities at the beginning of this note. For the upper bounds every allowed set on $S_T$ is free in the original interval. Apply the tree estimates on $\log_2 N$ and $b$. Thus the connections imposed by pins may be removed even in large components, retaining every full progression on the free sites.

In the [table without pins](../code/free_components.txt), at $n=52$, $L=4$, the loss is 8.2561 bits and ignoring components of up to 24 vertices leaves 7.3198 bits. At $L=3$ the same comparison is 5.9120 versus 3.7314. These fixed thresholds are far from an asymptotic test.
