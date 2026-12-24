# Erdős 302 · Diario de investigación

[Volver a la ficha](README.md)

## 21 de diciembre de 2026 · Selección

Consulté [Erdős Problem a Day](https://erdosproblemaday.com/) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems). Descarté 1038, 1039 y 1061 por antecedentes de solución. Elegí el [302](https://www.erdosproblems.com/302) por su parametrización elemental y porque se pueden comprobar exactamente instancias finitas. No existe una clasificación objetiva de dificultad. La [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/302.lean) pide el valor de la densidad. La conjetura de 1/2 ya fue refutada por Cambie.

## Intentos y antecedentes

* El empaquetado voraz de ternas disjuntas con N = 200000 deja cotas superiores por encima de 0,88. No alcanza la [cota anunciada de 0,830783022367](https://github.com/google-deepmind/formal-conjectures/issues/8352). Los ensayos son finitos.
* Consideré añadir pares con pocos factores primos pequeños a la construcción de Cambie. [Khanukov](https://github.com/khanukov/erdos302) ya obtuvo una mejora lineal usando el trabajo de Della Pietra. Abandoné esta vía porque tampoco identifica el óptimo.
* La convergencia y una fórmula variacional con error de truncación de orden (log R)^(-1/1000) ya figuran en el [manuscrito de Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density). [Çıracıoğlu](https://github.com/erenciracioglu-dotcom/erdos-302-limit-exists) formaliza la existencia y separa escalas. El manuscrito deja sin extraer las constantes y su estimación finita contiene un factor exponencial en el número de primos.

## Siguiente paso

Obtener un módulo numérico directo en N. Sumar los factores de la dilatación y los de las formas lineales en escalas separadas. Sustituir la inclusión-exclusión completa del recuento de coprimos por truncación de Bonferroni.

## Resultado candidato y comprobaciones

La [nota](proofs/rate.md) separa las escalas de v y d. Al sumar sobre k = n − 2j, el exponente B menor que 1 permite incluir las dilataciones pequeñas sin una estimación separada del problema de la tabla de multiplicar. El exponente de truncación obtenido es 0,0069. Una segunda aplicación de Bonferroni evita el error de contar todos los divisores del primorial. La estimación directa tiene exponente 1/150 en el logaritmo de N.

[check.py](code/check.py) certificó con fracciones que B+C supera 1,0092 y que el exponente de los vértices excepcionales supera 0,00692. Para N de 1 a 48 coincidieron las ternas directas y las parametrizadas, y también los máximos truncados y su descomposición para R en {2,4,8}. Para N hasta 24 se comprobó la codificación por inclusión y exclusión. Ejemplos finitos obtenidos son f(24) = 21 y f(48) = 41.

## Bloqueo para la pregunta completa

La serie final tiene un módulo explícito, pero sus sumandos codifican los mismos problemas finitos y no identifican una estructura extremal. Incluso para conseguir un error inferior a 1 con el teorema se requiere que el logaritmo en base 2 de N, redondeado hacia arriba, supere exp(45000). El siguiente paso es estudiar las componentes conexas dentro de cada bloque de números lisos y acotar el peso de los vértices de componentes grandes. Así se podría reemplazar la enumeración global por optimizaciones pequeñas con error medible.

## Revisión adversarial

Un subagente de GPT-6 recibió la nota sin el razonamiento previo y emitió un dictamen favorable sin objeciones. Revisó los dos márgenes numéricos estrechos, el redondeo en la segunda criba y el corolario de inclusión y exclusión. Esta revisión automática no certifica la prioridad del resultado ni sustituye la evaluación humana. Se clasifica como avance parcial.

## Envío del 21 de diciembre de 2026

[Versión enviada](https://github.com/davidautentico/erdos_problems_from_jaen/tree/62106023dcc5ca945e94cbb9741843f60dbaaa8c/problems/302). Erdős Problem a Day confirmó la recepción con identificador `kh2gmh`. Categoría `partial`, firmado como David Rosa, con uso de IA declarado. Queda en cola de evaluación.

## 21 de diciembre de 2026 · Componentes conexas

Revisé el [estado publicado por Khanukov](https://github.com/khanukov/erdos302) y la [ficha de antecedentes](https://erdosproblems.ai/wiki/problems/unit_fractions/E0302). No encontré una determinación de la densidad óptima. El segundo dictamen automático de la nota anterior también llegó sin objeciones.

### Intentos y resultados

1. Intenté limitar el tamaño de las componentes dentro de cada bloque liso. Para corte R fijo, el peso que queda por encima de K tiende a cero. [weights.py](code/weights.py) enumera patrones conexos normalizados por el máximo común divisor y calcula su peso racional por inclusión y exclusión. Al pasar de R−1 a R solo se suma la pérdida de independencia dentro de cada componente nueva. La serie para el déficit tiene términos no negativos. Para R = 2 y K = 3, la masa acumulada es 13/18 y la contribución al déficit es 1/36.
2. El control de tamaños falla uniformemente. A partir del [teorema de Maier y Tenenbaum](https://dms.umontreal.ca/~koukoulo/documents/slides/Divisors-NTWS.pdf#page=6), casi todo vértice tiene tantos vecinos menores como se prefije al crecer el corte. El paso a ventanas finitas usa la distribución ponderada por la función zeta. No se deduce que todos esos vértices pertenezcan a una misma componente.
3. Tampoco basta resolver exactamente algún corte fijo. Las progresiones aritméticas de tres primos del [teorema de Green y Tao](https://arxiv.org/abs/math/0606088) generan ternas disjuntas sobre vértices antes aislados. La caída de densidad entre R y su cuadrado es al menos una constante positiva por (log R)^(-3) para R suficientemente grande.
4. [components.py](code/components.py) mide componentes en grafos finitos y comprueba el empaquetado. Para N = 1000000 y R = 7 se verifican siete ternas disjuntas con los primos 47, 59 y 71. Es una comprobación finita. La [demostración](proofs/components.md) no depende de estos experimentos.

### Revisión y bloqueo

Un árbitro automático independiente revisó las tres secciones, incluidas las hipótesis de las dos referencias, y no dejó objeciones abiertas. No se ha certificado prioridad ni se dispone de revisión humana. La serie sigue requiriendo cálculos de independencia en componentes arbitrariamente grandes. El próximo paso es estudiar el cambio del óptimo al introducir una terna dentro de una componente grande. Se pueden comparar condiciones de frontera libres y fijadas a distancia creciente de la terna y medir en qué proporción coinciden las dos decisiones. La ausencia de una cota para esa discrepancia impide ahora cerrar el cálculo.

### Segundo envío

Erdős Problem a Day confirmó la recepción de la [nota sobre componentes](https://github.com/davidautentico/erdos_problems_from_jaen/blob/dfa1da5f88979e80faf03ba1197ffab982b938f3/problems/302/proofs/components.md) como avance parcial con identificador `42ts33`. Firmado como David Rosa con uso de IA declarado. Pendiente de evaluación.

## Local insertion tests

I checked [Khanukov's latest upper-bound materials](https://github.com/khanukov/erdos302) and the related [walk-tree method of Song, Yin and Zhao](https://drops.dagstuhl.de/storage/00lipics/lipics-vol060-approx-random2016/LIPIcs.APPROX-RANDOM.2016.46/LIPIcs.APPROX-RANDOM.2016.46.pdf). No priority claim is made for recursive conditioning.

### Approach and obstruction

A new triple costs one iff each endpoint belongs to every current optimum. Removing a queried vertex and adding its link constraints one by one reduces forcing to Boolean queries on smaller neighborhoods. Testing the links independently against the same base graph would miss interactions, so the recurrence retains all earlier links. [The proof](proofs/local.md) counts only certified losses. Their missing total is bounded by the mass of large components plus the previous truncation bound. This avoids requiring a small number of undecided queries.

A uniform fixed radius cannot work for the specified normalized observations. For the first type and dilations prime to 3, the decision alternates with the exponent of 2. At every fixed depth k, the two long-chain parities have the same normalized view. Even the better binary guess makes asymptotically at least 2^(-k)/27 errors per ambient vertex. Integer labels resolve this example. The full class contributes exactly 2/27 to the deficit.

### Tests and review

[local.py](code/local.py) checked 421 insertions for N from 6 to 48 against an independent cover recursion, including persistence of the decisions. It checked the path threshold up to 14 predecessors. The rational computation gives B(2,1) = 1/18 and B(2,3) = 7/96. These finite checks are not used in the proof. An independent GPT-6 reviewer found no mathematical objections and suggested explicitly proving strict positivity. Section 4 now exhibits a positive class of new decisions at every step of the series. No human review is claimed.

### Remaining obstacle

The coefficients no longer call a global extremum solver, but the recursive tree can still be prohibitively large. The error inherited from the primitive cutoff prevents a useful numerical determination of the density. A concrete next experiment is to contract maximal paths with two internal overlaps, retaining the Boolean response to each boundary state. Then measure the remaining undecided loss on the first two primitive levels, allowing absolute divisibility labels. At a branching vertex one must retain joint constraints between the ends of the contracted paths.

### Third submission

Erdős Problem a Day acknowledged the [local insertion note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/044f26ca888ce501896b5c30f80ea5f6cd112495/problems/302/proofs/local.md) as partial submission `e6exv3`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## Boundary compression and pair separators

The [status page](https://erdosproblems.ai/wiki/problems/unit_fractions/E0302) and [Khanukov's repository](https://github.com/khanukov/erdos302) still describe partial density bounds. For background on equivalence under gluing see [Jansen and Wulms](https://drops.dagstuhl.de/storage/00lipics/lipics-vol063-ipec2016/LIPIcs.IPEC.2016.17/LIPIcs.IPEC.2016.17.pdf). The [fourth note](proofs/boundary.md) derives the small tables directly. No priority claim is made for boundary dynamic programming.

### From paths to branching

A loose path of m triples with endpoint cover bits a,b costs max(0,ceil((m-a-b)/2)) internally. Its parity and a constant offset suffice even when the bits are pinned. A general two-terminal piece has at most six normalized responses if extra boundary purchases are allowed. The relaxation is unsafe when some terminal is forbidden, so the solver keeps exact tables.

Path compression alone leaves branching components. A single hit on each large primitive triple also fails to separate the residual constraints when a hit vertex is assigned cover bit zero. Instead the new sieve counts pairs of unmarked endpoints. After fixing the resulting boundary, no pair from a large primitive triple survives together. A maximal matching makes the existence estimate algorithmic. Combining it with the small-prime decomposition gives separators of size O(N/(log K)^(1/320)) leaving components of size at most K. This yields a subexponential exact algorithm for f(N) in polynomial space.

### Experiments and review

The first implementation added whole oversized components and was too slow in the test range. I stopped that run. The current [solver](code/boundary.py) removes redundant matching endpoints and splits oversized blocks one high-degree vertex at a time. It checks all four pinned states for paths of lengths 1 to 40 and agrees with independent cover search for every N from 2 to 48. [The insertion experiment](code/check_boundary.py) counts each (N, insertion) separately. At level 2 the depth-two test abstained on 27 of 176 insertions, including 26 losses. At level 3 it abstained on 65 of 133, including 12 losses. Exact elimination resolved all 92 abstentions. These are finite checks.

An independent GPT-6 reviewer verified the proof and recommended making the single event per prime explicit. This is now in section 2. On code review the reviewer identified a consumed generator when edges were supplied as an iterator. The solver and separator now materialize the edges and regression tests include the six-vertex counterexample. No human review is claimed.

### Remaining obstacle and next step

The separator is small relative to N but can still have unbounded absolute size. The current proof gives no useful evaluation of the limiting density. The next experiment is to eliminate each interior block into a cost function on just its adjacent boundary vertices, record the number of distinct variables per resulting function, and test whether the graph joining variables in a common function itself admits a much smaller separator. Independent treatment of the boundary bits would lose correlations.

The reviewer confirmed the generator fix, checked 132 further iterator cases and reviewed the 309 insertion comparisons. The final automated verdict had no outstanding objections.

### Fourth submission

Erdős Problem a Day acknowledged the [boundary note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/f76910ae1d75a2982f713aec9458ba4896f4a31b/problems/302/proofs/boundary.md) as partial submission `5zybhb`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## 22 December 2026 · Joint boundary optimization

### General experiment

[joint.py](code/joint.py) tabulates each interior component on its adjacent boundary and eliminates a variable only after combining every table that contains it. For K = 6 and 12 and every N from 2 through 48 it agreed with the independent minimum-cover recursion. The output includes the largest initial block scope and the induced width for the chosen elimination order. Keeping a distinct table per block initially saves work, but eliminating one bit can join several scopes. Small examples do not establish an asymptotic width bound.

### A subfamily with a joint optimum

I checked [Khanukov's v0.3.0 source](https://github.com/khanukov/erdos302/blob/4abf9b466b3e0d920ce918a8a7d7579ed4cf34ae/upper-0830783022367/paper/Erdos302_0830783022367.tex) and [verification guide](https://github.com/khanukov/erdos302/blob/main/docs/UPPER_0830783022367_VERIFICATION.md). The published coefficient by itself would not suffice. The support of the certificate matters. It charges internal incident vertices and isolated triples with two prime factors in (257,160000]. I used primes in (160000,5000000] for the progression and kept at most one label factor above 257. Restricting to odd labels makes the label recoverable even at shared vertices.

The [new note](proofs/prime-paths.md) combines the old first-incidence test with path optimization. Fixed parity packing can miss short runs as the dilation window moves. A signed sum over consecutive intersections counts exactly the minimum cover of each active run after rounding the windows inward. [paths.cpp](code/paths.cpp) computes the integral. [paths.py](code/paths.py) checks small cases by direct sweep, verifies labels and certifies the extra density above 1/100000. The resulting bound below 0.830773022367 depends on the earlier computer-assisted result. I did not replay the old interior and exterior ledgers.

### Remaining obstacle

There is no matching lower bound. If a number can play several roles in distinct progression families, its deletion may pay for several paths at once. To extend this approach, first add a second label family allowing a factor of two. Enumerate the resulting identifications between private vertices and neighboring paths and test whether the graph on the previously separate paths has bounded elimination width. Adding their previous credits without reoptimizing would double count omissions.

### Review

An independent GPT-6 reviewer reproduced the full new path computation and all 94 small comparisons, checked the support of the imported result against the pinned manuscript, and reported no open mathematical objections. The C++ standalone default was aligned with the explicit 5000000 argument already used by the verifier. Neither the review nor the new certificate constitutes a human review or a replay of Khanukov's ledgers.

### Fifth submission

Erdős Problem a Day acknowledged the [prime-path note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/3f92857fda29da3a1ff2aa3c5e844a95a7cfd26d/problems/302/proofs/prime-paths.md) as partial submission `k3awka`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## 22 December 2026 · Interacting paths and a lower construction

### Interactions

The doubled row with progression (160019, 160169, 160319) and the original row with progression (160019, 160319, 160619) share a vertex. One omission can pay for both. Section 7 of the [sixth note](proofs/lower.md) separates the two layers using the product of the pair gap and the power of two in a vertex. Within each residue class the sweep needs only three pending bits. It solves any subfamily of these two layers exactly. No conclusion for the full graph follows from its restricted optimum.

### Lower bound for the full problem

I checked [Khanukov's lower endpoint](https://github.com/khanukov/erdos302/blob/main/lower-lean/explicit-overlay/README.md) and its [definition of commonL](https://github.com/khanukov/erdos302/blob/main/lower-lean/explicit-overlay/fixed-mixed-composition/CommonL.lean). A strict gain was already proved using Della Pietra's construction. The new comparison is against the explicit endpoint only. I returned to the rough additions considered at selection. Every conflict has an added middle entry. Applying identical prime-factor restrictions to all vertices would spend too much of the small extra density. The new proof uses two different first-crossing tests, a weighted two-variable sieve, and the [known truncation limit](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density). The resulting eventual gain over 5/8 is exp(-614). The argument is independent of the computer-assisted upper ledgers.

### Checks and review

[lower.py](code/lower.py) checks the critical exponent with rational arithmetic and compares all 256 subfamilies on four starting columns with exact covers. At N = 100000 with roughness cutoff 31, 383 additions produced 32 conflicts before pruning. This finite example cannot be extrapolated. A separate GPT-6 reviewer checked the lower proof, verified the two-layer argument and reported passing another 500 random ten-column comparisons. The reviewer's suggested clarifications on the interval inequality, final sum and input grouping have been incorporated. No mathematical objections remain from that review. It is not human peer review.

### Obstruction and next step

The bounded-state sweep relies on a single invariant per shared vertex within the specified progression families. General reciprocal triples can change the prime-pair representation. The simultaneous deletion estimate counts every surviving triple separately, potentially paying many times for a shared vertex. A concrete next experiment is to group surviving triples by their added middle vertices and compare the number of such vertices to the pairwise overlap count for each dyadic scale. A uniform estimate of the union over scales would be needed to lower the roughness threshold significantly. The upper and lower bounds remain far apart.

### Sixth submission

Erdős Problem a Day acknowledged the [lower construction](https://github.com/davidautentico/erdos_problems_from_jaen/blob/f21c5379012abc50546d2e1753a511eddffd61b4/problems/302/proofs/lower.md) as partial submission `z4ez3c`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## 22 December 2026 · Grouping by middle denominator

### Prior work and experiment

I checked [Khanukov's repository](https://github.com/khanukov/erdos302) for the prior strict gain and used our [sixth note](proofs/lower.md) for the weighted box sieve. The [truncation theorem](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density) permits taking the ambient limit first. The new lower argument does not depend on the upper-bound ledgers.

For a middle b = 2m every witness comes from coprime u < w ≤ 3u with uw dividing m. [middle.py](code/middle.py) compares that enumeration with direct primitive triples and verifies the retained sets. At N = 1000000 and Z = 2 the 8052 conflicts have 3588 distinct middles. Of these, 1564 occur on multiple scales. The count of unordered conflict pairs with the same middle splits into 1536 within one scale and 12473 across scales. At Z = 31 only 5 pairs remain, all within one scale. Finite overlap rates do not justify a uniform asymptotic saving.

### Proof and limits

Charging every scale separately can lose the entire density of the surviving middles. The [new proof](proofs/middle.md) keeps a decreasing event on prime-exponent prefixes. A Poisson coupling and cyclic rotation control the probability of satisfying all tests at once. Positive association retains most of this event through the short divisor tests. At intermediate scales the terminal prime count is used even for an earlier divisor pair. Late conflicts use the previous weighted sieve with new parameters. The resulting explicit increment is exp(-62), replacing exp(-614). Late conflicts can still be counted repeatedly.

### Obstruction and next step

The candidate set is contained in Cambie's set plus a single residue class on (N/5,N/4]. Even before deletions its density is at most 51/80. The current upper estimate is much larger and may itself be loose. Further optimization of this template alone cannot match it. Next, allow additions with odd part in a second interval, starting with odd entries between N/4 and N/3. Quantify which pairs of upper-half entries would have to be removed for each new smallest entry, and test shared removals by exact bipartite incidence counts before attempting an asymptotic construction.

### Review

A separate GPT-6 reviewer checked the probability argument, sieve hypotheses, limiting steps and constants. The reviewer noted that the initial script lacked the promised rational checks. I added bounds(), clarified the weak inequality for u and had the reviewer rerun the checks and all nine examples. The final automated verdict had no outstanding objections. No human review is claimed.

### Seventh submission

Erdős Problem a Day acknowledged the [middle-denominator note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/607eb43a83bf40daa0a261fee9c6e2f9d666db5b/problems/302/proofs/middle.md) as partial submission `3mgybz`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## 22 December 2026 · External review corrections

The [verdict table](README.md#external-review-record--22-december-2026) supersedes the pending statuses in the original receipts. Six notes received UNVERIFIED. The prime-path computation received PARTIAL subject to the earlier certificate. The defect submission dad5kd belongs to 307 and is recorded there. No review supplies a full proof check. Two details of the external summaries need care. In components.py the last three fields are isolated vertices, vertices in components of size at most ten, and largest component size. In local.md the operation inserts a triple, not a vertex.

Our previous numerical comparisons omitted stronger preprints. [Koch v2.0](https://doi.org/10.5281/zenodo.25133152) already uses both odd strips and prime-factor filters, and describes qualitative two-hit removal. [Sokolenko](https://doi.org/10.5281/zenodo.25160008) also develops the odd construction. The prime-path improvement relative to Khanukov v0.3.0 remains weaker than [Koch's published preprint bound](https://doi.org/10.5281/zenodo.24447987). These results and further conditional refinements are recorded in the overview. The best known constants were not independently certified here.

## 22 December 2026 · Odd additions and necessary upper omissions

[odd.py](code/odd.py) groups conflicts by smallest entry, then removes upper endpoints that each release at least three single-conflict candidates. At N = 1000000, 7706 of 41667 candidates initially conflict. The construction retains 658961 without upper omissions and 659042 after 37 omissions. All four finite examples beat 51/80. Almost every odd entry in the open strip has a close divisor pair as N grows, so the no-swap gains cannot be extrapolated.

The [local gain note](proofs/odd.md) treats every fixed missing interval. Exposing the largest prime in a close pair bounds the number of possible ratio windows, while a Poisson prefix condition suppresses overlaps. The weighted sieve controls late conflicts. This yields a quantitative improvement for the restricted problem when filling any fixed gap and forces upper omissions throughout near-optimal restricted sets. It does not establish an unrestricted limiting density above 51/80.

An independent GPT-6 reviewer checked the estimates, the use of lower.md, the close-divisor reference and the finite experiment. I clarified the choice of s near one, the finite prime list and the batch implementation. There were no outstanding mathematical objections. This is an automated internal review only.

The main obstacle is estimating the absolute density of the restricted optimum. Next, partition the strip into bins and measure the number of single-conflict candidates released per upper deletion after applying the prefix filter. A useful lower bound would have to control the shared removal cost across bins uniformly in N. The favorable finite ratios alone are insufficient.

### Eighth submission

Erdős Problem a Day acknowledged the [odd-strip note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0dd6606b21d78107f71d9bc2300ce9979ac776a8/problems/302/proofs/odd.md) as partial submission `rh63r5`, signed David Rosa with AI assistance disclosed. External evaluation pending.

## 22 December 2026 · Five reviewer questions

The [combination proof](proofs/combined.md) addresses k3awka. Direct addition fails because Koch's November exterior rows can contain our label 1. Restricting that label to row primes above one million while retaining the other labels gives an extra 9,940,439,062 units of 10^-15 on top of Koch. Replacing the November exterior extension and separating five ranges by the third prime factor above 160,000 gives 15,640,095,084 such units beyond Khanukov plus Koch's two internal gains. The resulting upper bounds are 0.830301662389078 and 0.830299531019600, conditional on the cited upstream computations and their support. The [checker](code/combined.py) passed direct comparisons on three small windows and the full six integer sweeps.

The [review replies](proofs/review-notes.md) locate Khanukov's truncation exponent on pp. 2 and 12 (kh2gmh), derive the needed close-divisor statement from Maier and Tenenbaum p. 122 (42ts33), work the one-round parity example (e6exv3), and count a separator at N = 10,000 and K = 100 (5zybhb). The [audit](code/separator_example.py) matched all 2,362 selected vertices against the original algorithm. This finite check leaves the asymptotic proof for external assessment.

[Koch v2.0](https://doi.org/10.5281/zenodo.25133152) reports stronger conditional estimates. The obstacle to transferring this calculation is support overlap with later exterior packings. Next, extract the prime pairs used by the later ledgers and exclude occupied vertices before integrating alternating runs. Simply subtracting the present credit from the later coefficient is unjustified. The optimal density remains open.

Two separate GPT-6 agents reviewed the additions. The first reproduced the separator counts and checked the four replies. I corrected the reference to Theorem 1.1, item 2. The second checked overlap, integration and arithmetic independently from the six tabulated integrals. I clarified that the unrounded credit is subtracted before rounding the final bound up and strengthened both assertions to the displayed decimals. Replaying the table passed both assertions. The second reviewer checked the fixes and raised no further objections. These were internal AI reviews.

Erdős Problem a Day acknowledged partial submission `3ka43d` for the [combined proof and replies](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ce54bcb9239138473a55c719a805e36dd83f8515/problems/302), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Removing overlap at terminal block heights

Read [Koch v2.0](https://doi.org/10.5281/zenodo.25133152), Supplement U, and [Khanukov's draft](https://github.com/khanukov/erdos302/pull/29) at e1fc08de. The published supplement describes twelve exploratory exterior contributions without providing their rows. The three outer bands in the archive belong to the separate 0.830073026093017 calculation. Direct prime-pair filtering against the twelve is blocked. Koch already observed the correction from replacing 5/76 by the actual Euler product. Simple backward propagation using one deletion per active maximum gave no gain in an exploratory sweep through 500000.

The [new note](proofs/frontier.md) merges the two rank profiles by maximum, extends them via first incidences and transfers ordinary jumps through primes that cannot cross at the current height. It replaces the profile inside each block once. The full run through 17,800,000 gave 330 improving Koch anchors and 18,420 changes in excess rank. The conditional upper bound is 0.827549195312679. It requires the inherited tables and outside accounting specified in the note. All five input digests are pinned. The upstream chains have not been independently replayed.

The credit beyond 285,000 exceeds two omissions per million. If Koch's exploratory estimate leaves the corresponding incident vertices available beyond the inherited rank, this yields 0.827495987423160. This implication is separate from the main result. Next, obtain the twelve support lists and the booked per-height profile, then check whether any paid exterior vertex is incident to an internal edge in those heights. Where the profile exceeds the inherited rank, recompute the positive excess over that actual payment. Until those inputs are public, the stronger numerical comparison is unresolved.

Two independent GPT-6 agents reviewed the method. The first compared direct triple enumeration through 1200, checked the prime jumps and independently reproduced the early credit through 285000. The second replayed the full computation and checked the proof and both subtractions. I clarified the quantifier and normalization for the outside assumption, distinguished sufficiency from equivalence and strengthened the splice assertion to require equality at height 285000. The complete run passed again. These checks are internal AI review only.

Erdős Problem a Day acknowledged partial submission `hkw8dj` for the [reviewed note and code](https://github.com/davidautentico/erdos_problems_from_jaen/tree/3f01602450672874df097494386503ff6621cd69/problems/302), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Replacement exterior contributions

Checked [Koch v1](https://zenodo.org/records/25125656), [v2](https://zenodo.org/records/25133152), the November computation archive directory and [Khanukov PR 29](https://github.com/khanukov/erdos302/pull/29). Both December supplements give only an aggregate exploratory comparison. The three outer bands are for a different endpoint. Neither those numbers nor the net difference of approximately 53.20517 per million identifies the twelve original supports. No reconstruction of those exact contributions is claimed.

The [replacement proof](proofs/exterior.md) uses sums and differences of primes. Factorizations and interval restrictions separate the even vertices. The odd vertices give priority to sums. The initial five-million experiment gave about 48.34 omissions per million, below the required 53.207889519. Raising the cutoff to fourteen million and scanning both signs jointly gave at least 58.721198407 per million. The [driver](code/exterior.py) supports fast arithmetic replay and a full sweep. The first five path integrals come from the earlier calculation. The last integral and all 772 sum and difference bins were generated in this round. The [independent small test](code/exterior_test.py) checked 13,744 rows and 341,304 scaled vertices.

The target has not been certified. The new family avoids all internal incident vertices and the region with two medium prime factors. The frontier note's outside hypothesis alone allows already paid omissions on the new family. A sufficient condition for 0.827495987423160 is that the inherited outside count loses at most 5.513308888 omissions per million after excluding these vertices. Next, recover the decomposition of the iteration 23 coefficient including the stage 14 and 17 payments. For each noninternal charge outside the two-medium-prime region, bound its possible intersection with the new sum and difference rows. Record the total loss before combining bounds.

Two GPT-6 reviewers audited the proof and replayed the saved tables. I added the missing explicit condition that t be 257-smooth for r at most 160000, already enforced by the code. I clarified the outside-support requirement and included the two weight formulas. Both reviewers checked the corrected result and reported no remaining objections to the standalone estimate. Neither reviewer regenerated the large tables. The conditional implications still depend on the imported accounting.

Erdős Problem a Day acknowledged partial submission `f5deyb` for the [exterior estimate](https://github.com/davidautentico/erdos_problems_from_jaen/blob/cee6a55ea5957b0c206ef2c7cea23222d38674ff/problems/302/proofs/exterior.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · External review and truncation follow-up

Checked the three public #302 reviews against the correspondence. [3ka43d](https://erdosproblemaday.com/submission/3ka43d) and [hkw8dj](https://erdosproblemaday.com/submission/hkw8dj) are VERIFIED as conditional statements. Two readers checked each, with the second blind to the first. The six path integrals and both constants were independently reproduced. The site also enumerated all 17,800,000 heights, matched the three rank gains and the 0.827549195312679 ceiling, and found agreement with the supplied exact cover numbers through 1781. The underlying ledgers, rank tables and support assumptions remain unchecked. The four earlier clarification verdicts are unchanged. No verdict was found for f5deyb.

Updated [frontier.md](proofs/frontier.md) to credit Koch v2.0 Supplement U for the earlier estimate of about 6.87 omissions per million. Our first two displayed contributions total 6.868640355 per million. The extension above height 285000 gives another 2.153683063 per million. The unresolved overlap condition for the exterior result remains in force.

The [local-gain review](https://erdosproblemaday.com/submission/rh63r5) is PARTIAL. The referee re-derived the local argument including the two-variable sieve, leaving the imported uniform tail cover unchecked. The [new appendix](proofs/odd.md#appendix-a-uniform-tail-cover) supplies the qualitative estimate needed here by adapting the weighted argument of rate.md. A separate GPT-6 reviewer checked the moment bound, residue comparison, scale summation, and fixed-interval margin. I clarified the real cutoffs and multiplicities. This does not change the site's verdict on the submitted version or establish the stronger rate claim. Next, seek a focused check of the appendix and continue the outside-support audit separately.

Erdős Problem a Day acknowledged follow-up `787j6q` for the [new appendix](https://github.com/davidautentico/erdos_problems_from_jaen/blob/d3018a07bcf55c9af7d9bec412f8f908852bbeae/problems/302/proofs/odd.md#appendix-a-uniform-tail-cover), signed David Rosa with AI assistance disclosed. It also records the Koch attribution correction. External review of the appendix is pending.

## 22 December 2026 · Locating the inherited payments

The [overlap audit](proofs/overlap.md) enlarges the protected region from blocks through 5003 to blocks through 160000. The prime-removal rule trims only the multipliers or bins that might lose isolation. The retained exterior credit is at least 57.562506493 per million. All internal iteration 23 rank contributions are safe under their rank hypotheses. For 0.827495987423160 it suffices to locate the inherited outside count in the enlarged region or D, allowing a shortfall of 4.354616974 per million. This is a sufficient condition. We have no proof of that shortfall bound for the full iteration 23 coefficient.

Checked the [draft report](https://github.com/khanukov/erdos302/pull/29) at e1fc08de, the complete upper-v0.4 subtree, the archive pins and the inheritance verifier. The iteration 14 scalar and iteration 17 data enter via iteration 19. The public verifier expects archives 20–23 as separate inputs. No accessible support decomposition was found. A scalar upper bound does not imply the needed location of the omissions.

A direct comparison of terminal ranks alone failed to recover the earlier coefficient. The [alternative calculation](code/rebuild.py) instead merges all 670 prime levels of the v0.3 correction file with the reference ranks and the frontier terminal profile through 17,800,000, sweeping to 63,000,000 at each stage. The resulting 0.828333464205933 is conditional on the specified rank and packing inputs and misses the target by about 837.48 per million. It uses no inherited global coefficient. The gap cannot be interpreted as measured overlap.

Next, obtain the original payment decomposition feeding the iteration 19 scalar. Classify each retained charge by the largest prime after removing the common gcd of its triple, or by membership in D. Only charges outside both protected regions need a separate intersection test. Compare the sum of unmatched credits against 4.354616974 per million, without adding superseded payments.

Two GPT-6 reviewers audited the isolation lemma and the reconstruction separately. I strengthened the table checks, changed the mass computation to divide with remainder before multiplying by the interval length, and directed subprocess output to a temporary file. Both full sweeps gave byte-identical tables. The reviewers confirmed the short arithmetic replays and the conditional interpretation. Neither independently regenerated the large inputs or verified the inherited witnesses.

Erdős Problem a Day acknowledged partial submission `94k8h2` for the [overlap audit and reconstruction](https://github.com/davidautentico/erdos_problems_from_jaen/blob/7abf489c70f4200f5064171d62fab7f56cc0d634/problems/302/proofs/overlap.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Bounding loss by exceptional primitive shapes

[Primitive heights and repairs](proofs/templates.md) gives 53.387129427 omissions per million outside all incidences of primitive height through 23,112,607,500 and outside the previous protected sets. The alternative prime cutoff 205000 gives 53.322058601. These are separate exterior estimates. Neither uses the inherited coefficient.

For a fixed finite set of exceptional primitive shapes, restoring one vertex per affected dilation costs at most 0.214855151340 times the sum of their reciprocal heights in density, up to a vanishing remainder. At the original cutoff the 4.354616974-per-million budget accommodates 259428 shapes above height 12,800,080,000. At the larger height cutoff it accommodates 19281 after paying for the discarded rows. These sufficient tests require that the inherited outside count hold for every cover of the specified subfamily. The 0.827495987423160 ceiling remains conditional on this and the frontier inputs.

Treating every pure pattern above h = 8 as exposed lost too much at prime cutoff 200000, leaving 53.206294541 per million. Scanning through h = 32 gave 53.736665599. The height variant saves further credit since two primitive factors above 160000 cannot fit in one entry below 160001 squared. The full sweep reproduced 772 table rows. Direct enumeration agreed on 16599 small rows and 3600 cells.

Rechecked the [draft](https://github.com/khanukov/erdos302/pull/29), its public commits, the [inheritance manifest](https://github.com/khanukov/erdos302/blob/e1fc08de7105d35fb434a67c708b32d666ef7566/upper-v0.4/inheritance.json) and the [earlier snapshot](https://github.com/khanukov/erdos-302/blob/main/STATUS.md). No support inventory for iterations 14 and 17 was located. Next, recover the subfamily supporting the outstanding iteration 19 balance, verify its outside-count property through iteration 23, divide each exceptional triple by its gcd, deduplicate and sum reciprocal maxima. Counts of rank jumps alone do not control this sum.

Two GPT-6 reviewers identified a gap in the first isolation argument. A large prime absent from the incident entry may divide the other two. The corrected proof invokes isolation against ordinary triples after division by the common rough part. Both reviewers accepted the correction and the conditional repair calculation. Their checks do not verify the inherited payments.

Erdős Problem a Day acknowledged partial submission `bg5ppt` for the [primitive height and repair note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0a44dca11ffc8b2006b63e6ad54e5c85e2c5fa6a/problems/302/proofs/templates.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Reconstructing the outside balance

[Payment audit](proofs/balance.md) separates the iteration 23 outside requirement from the 670-stage recovery using pinned parent.json, paid23.xz and previous-thr.xz. The requirement is at most 30104.563871314 per million. The reconstructed internal tail pays at least 29080.266728018 and together with the v0.3 exterior at least 29261.573395267 per million, under the stated rank and packing assumptions. The gap between unrounded estimates is at most 842.990476046 per million. It cannot be assigned to iteration 14, iteration 17 or overlap. Replacing the frontier ranks at 311243 heights improves the conditional ceiling to 0.827549194928295 and the loss allowance to 4.355001358 per million.

Checked the current [draft report](https://github.com/khanukov/erdos302/pull/29) against the earlier copy, searched by the iteration 18 digest, inspected public branch and fork listings, DataCite results and the [November archive](https://doi.org/10.5281/zenodo.24447987). No payment witnesses for iterations 14 and 17 were located. November uses v0.3. Its 69490200-row packing is a comparison case with known scales. Applying the unfiltered reciprocal-height charge there fails at 28.519994491 per million. Counting the permitted dilations instead preserves 0.035718269919384439 per million alongside the full exterior construction. This gives 0.828333428487664 under the independent reconstruction assumptions. No identity between the November packing and any later inherited term is assumed.

Next, obtain the source behind the iteration 19 payment, starting with the iteration 18 ZIP pinned in the draft report. For each surviving term identify the disjoint region and any scale restriction before applying the reciprocal-height test. A scalar and terminal threshold file alone cannot locate those terms. The proposed 0.827495987423160 ceiling remains uncertified.

Two GPT-6 reviewers separately checked the disjointness and payment accounting. One reweighted the saved progression rows using high-precision decimal arithmetic. The other checked the 670 rows and the direction of the rounding in both uses of the inside sum. I clarified the two distinct primes in the earlier packing and the rank assumptions. Neither review verifies the missing historical payments.

The published replay reproduced the inside sum and both conditional ceilings. Erdős Problem a Day acknowledged partial submission `9zbr4u` for the [payment audit](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c9b58b64b77e8adb4d01061a463e5f80b31492ca/problems/302/proofs/balance.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Independent prime-stage transfers

[Two sweeps](proofs/sweep.md) use the public finite profiles as rank hypotheses without either historical archive, the parent coefficient or the outside-count assumption. The independent ceiling is now 0.828185091477064. The remaining distance to 0.827495987423160 is 689.104053904 per million. The old 842.990476046 was an outside-only comparison.

A backward height sweep alone brought the internal estimate to 0.171427229956658. I then enumerated 174752680 new triples at primes 5 through 5003. Exactly 6811 were isolated at birth in both child graphs. A global check found all 20433 vertices distinct. A separate divisor enumeration through two million matched the intervals and projected costs on 4957708 triples. The isolated intervals have direct weight 7.630529745 per million and even persistent forward propagation alone is capped at 43.815400952.

The second sweep used explicit covers to project 3627152 anchors, exact small jumps, isolated crossing payments and reverse height updates. The apparent improvement of 1409.169 per million through prime 4999 largely disappeared on paying only the remaining increment at 5003. The final internal lower estimate is 0.171574844939010. Reprojecting produced 60758 more anchors. The running maximum of their excess reaches only 13. Section 5 bounds their possible gain under ordinary forward closure by 3.223955862 per million. This does not bound arbitrary further research.

Next, target the stages where single-prime cover costs consume projected rank gains. Test direct deletion of several primes together against the sum of their individual prices at the same height. A single chosen vertex can cover new triples from more than one stage. Reuse the two-sweep profile as a floor and compare the final integrated mass after the terminal replacement.

Two GPT-6 reviewers checked the split eligibility, reverse transfers, finite figures, and the forward majorants. Independent checks reproduced the projected anchors and the six increases used in the final bound. I clarified the stage range of the price test and distinguished the difference of lower estimates from a certified difference of exact integrals. The imported witnesses remain assumptions.

Erdős Problem a Day acknowledged partial submission `f454md` for the [isolated crossings and two sweeps](https://github.com/davidautentico/erdos_problems_from_jaen/blob/61e2f58d68f6739f2c850f07cf4aa5d4ad44f955/problems/302/proofs/sweep.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Joint prices and an obstruction at prime 773

[Joint price note](proofs/joint-prices.md). In the 7-smooth blocks the two optimal separate prices for deleting 7 and 5 exceed the joint price by at least 2/735 in aggregate density. At heights 30 through 39 even the optimal joint price leaves the projected rank below the earlier known rank. This is a concrete failure of identifying raw price savings with new omissions.

Across the 668 prime additions, I compared 1314 intervals including 646 nonsingletons. The control uses exactly the same new greedy rule on singleton intervals, retaining cheaper old and exact prices. Joint projection improves 1821191 sampled ranks over that control. A running maximum bounds its extra forward gain by 16.083253077 per million. After replacing the old ranks and recomputing all 670 mass corrections, the ceilings are 0.828173611144392 for singletons and 0.828173542945073 with joint deletions. The incremental integrated gain over singletons is at least 0.068199277 per million. The gap to 0.827495987423160 is 677.555521913 per million. The public finite ranks and exterior credits remain hypotheses. No inherited global scalar or iteration 14 or 17 archives enter this computation.

A separate comparison permits optimal joint prices at every integer height through 63000000, arbitrary consecutive block sizes, maxima, monotonicity and ordinary forward splits in any order. If all stages before prime 773 stay at the original two-sweep profiles, this cannot produce a ceiling below 0.827497136241656 with the fixed exterior credits. Two reviewers spotted a missing tail in the first version. I included geometric repetition of the excess above the cutoff and used the unit-increment property of the final profiles to sharpen the cell integration. Both reviewers checked the corrected argument. The actual experiment also changes earlier stages.

Next, target the stages below 773. A joint cover of the deleted edges can waste payment by ignoring which vertices were already available in a minimum earlier cover. Test an extension that exchanges vertices of that earlier cover, starting from the 5 and 7 example, and certify a bound on the net increase in cover size. Repeat the final integrated comparison with the same exterior credits.

The separate full divisor enumeration rebuilt 174752680 triples and verified the nested prices for all 1314 intervals. The baseline sample file matched the prior sweep byte for byte and all 670 baseline integrals matched. The individual stages of the long replay were tested with their saved intermediates. The new one-command wrapper was checked by inspection and short replay. Neither the tests nor the GPT-6 reviews establish the imported hypotheses.

Erdős Problem a Day acknowledged partial submission `fjz79g` for the [joint price calculation and stage-773 obstruction](https://github.com/davidautentico/erdos_problems_from_jaen/blob/95ef0014ce371765d3d3f08955699040a4b1149e/problems/302/proofs/joint-prices.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Minimum-cover exchanges below 773

[Exchange note](proofs/exchange.md) and [finite verification](code/nesting.py).
For primitive cutoffs 3 and 5 any pair of minima loses at least
203N/194400 − O(1) old vertices. For 5 and 11 the corresponding
lower bound is N/8085 − O(1). Heights 112–119 admit nested optima
for each adjacent pair through 7 but no nested endpoint pair.
In the stage graphs at heights 162 and 175 every fixed earlier minimum
costs seven additions while replacement costs six net. None of these
forced changes can simply be credited as new omissions.

Restricting the old witness to the first incidence of its center
was ineffective. Allowing all witnesses with two leaves delayed 2526
of 118056697 edges. Removing vertices with no private edge gave a
stronger control. Delays improved 11475 samples over that control,
but even their persistent forward envelope is only 144.393745205
per million. The [773 obstruction](proofs/joint-prices.md#4-a-limitation-even-with-optimal-joint-covers)
also applies to exact net increases under its frozen-stage restriction.
The earlier majorant evaluated at 769 instead gives only
0.827490138132337 as a lower endpoint on achievable ceilings, too
weak to rule out the target there.

[Integrated comparison](proofs/exchange.md#3-integrated-comparison).
The conditional ceiling with the same rank and exterior inputs falls
from 0.828173542945073 to 0.828173444672132 by trimming and to
0.828173418368533 with exchanges. The remaining gap to the target is
677.430945373 per million. All 670 baseline sums agree and the sample
stream matches byte for byte. The previous projection also reproduced
byte for byte with the optional arguments omitted. The new stages used
saved inputs. The upstream profiles remain assumptions.

Next, test changes that remove a vertex of an earlier minimum and
replace it with several already budgeted vertices of the new cover.
Start with heights 162 and 175. For a chosen new set S, delete old
edges hit by S and certify a fall in the remaining old minimum by
branching on a small subfamily with all possible boundary choices.
A fall of one pays for a replacement even where the two-leaf rule
cannot. Measure the effect after the terminal stage.

Two GPT-6 agents reviewed the reasoning and computations. Independent
enumeration confirmed the finite minima, compulsory vertices and
extension costs. I added a nested example showing why the doubled
excess is needed locally and an explicit assertion for the envelope.
The second reviewer checked simultaneous replacements, price streams,
projected differences and final rational arithmetic. No objections
remain from that review. The log entry at 769 is exploratory and can
be reproduced by setting CUT to 769 in joint_limit.py and running
compute and report on the second sample file. Its final target
assertion then fails as expected.

Erdős Problem a Day acknowledged partial submission `aqhkva` for the [exchange note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/786b9c83103f9fa4347b3f47bdacaab846699fee/problems/302/proofs/exchange.md), signed David Rosa with AI assistance disclosed. External review pending.

## 22 December 2026 · Paying for multiple replacements

[Budget theorem](proofs/surcharge.md). Starting by optimizing the
new edges alone can prevent an optimal union, even if the old
cover is then completely reoptimized. At the prime additions 5 and
7 at heights 162 and 175 this costs one and two extra vertices.
Explicit one-out, seven-in replacements attain net cost six.
At 175 each addition meets at least three previously missed
new triples.

For primitive cutoffs 3 and 5, [39 intervals](code/surcharge.tsv)
give the exact extension tradeoff on all blocks of height below 384.
In the full families first optimizing the new edges costs at least
1553N/324000 − O(1) extra vertices. To reach a combined minimum one
must allow at least 1939N/324000 − O(1) vertices beyond the minimum
for the new edges alone. Section 3 gives the full limiting budget
curve by linear programming duality with uniform finite-size error.
These excesses cannot be added to the density credits.

[Projection experiment](proofs/rotation.md). An old edge qualifies for
removal when every incident old edge meets the chosen new cover.
The original attempt to price only the induced matching at 162 and
175 did not attain the exact exchange prices. At 540 two disjoint
edges qualify together even though one lacks two leaves.
An independent divisor-based check verified 141269 covers and their
matching certificates. The 25222 discounts counted with repetition
changed only 195 projected ranks and can add at most 2.268334434
per million with the other prices fixed. In the streaming covers
we also prioritized vertices that permit several previous selections
to be dropped. Rechecking private edges is necessary since potential
deletions can conflict.

[Limitation at 727](proofs/drawdown.md). Replacing the whole excess by
a grid envelope wasted the exact integrated correction data. Instead
bound just the difference from the running maximum after removing
known child jumps. The resulting ceiling lower endpoint for this
method is 0.827497863788766 with the original early stages frozen.
Even retaining the combined gains below 727, the lower endpoint
is 0.827496065086499, above the target by 0.077663339 per million.
The stronger calculation subtracts the part already earned by
anchors at 727. This is a restriction on further reverse transfers,
height monotonicity and ordinary splits. It does not exclude other
rank inequalities or changes to the earlier profiles.

The [670-stage table](code/rotation.tsv) gives a conditional ceiling
of 0.828170253606722 for the expanded control and 0.828168401685621
for the combined projection. Relative to the earlier 0.828173418368533
the difference of the rounded ceilings is 5.016682912 per million.
The target remains 672.414262461 per million away. The second-sweep
samples match byte for byte. The upstream profiles and exterior
packing assumptions are unchanged.

Next, examine crossings at primes below 727 that meet nonisolated
vertices. For each crossing, condition on which of its endpoints
can lie in minimum covers of the two child graphs. A crossing
missed by every child optimum forces one additional omission.
To combine several such gains require disjoint witnesses with
certified cost for every boundary choice. Start with heights near
the first affected projections at primes 241 through 281 and test
the gains after the full closure. A forward inequality of this kind
is outside the 727 obstruction.

Three GPT-6 reviewers checked the budget theorem, the replacement
and projection routines, and the 727 obstruction. I corrected a
missing final row in the budget table, supplied the intermediate
stage witness at 175, and spelled out both midpoint weights. The
39-row checker passed. Independent integration reproduced both
727 endpoints and the combined and control ceilings. The large
stages used saved intermediates. Full replay commands and the
scope of the separate witness check are in the projection note.

[Attribution check](proofs/rotation.md#3-what-survives-projection).
Repeating the forward calculation without matching discounts, but
with both scoring runs, gives 81 nonzero correction differences.
The old matching rule adds only 0.000189448 to 0.000189456 per
million at this point. Scoring within the new cover accounts for
at least 1.851731601 per million over the expanded control. Old
discounts from isolated removable vertices are a low priority
unless the eligibility criterion changes substantially.

Erdős Problem a Day acknowledged partial submission `k2xfn9` covering the [budget theorem, exchanges and 727 limitation](https://github.com/davidautentico/erdos_problems_from_jaen/blob/1fbb24eaca8cfee6567ae4e9b96d6a3d7a21a4f2/problems/302/proofs/rotation.md), signed David Rosa with AI assistance disclosed. External review pending.

## Joint crossings through 719 and incompatible child covers

[Proof and replay](proofs/crossings.md) · [intervals](code/bands.tsv) · [single-split witnesses](code/star.tsv)

The first test at height 45000 failed for individual primes 241
through 281. No row of the isolated search there survives with
the immediately preceding base. Relaxing to two free divisible
endpoints gave 52802 candidates below 727 over the full search.
Of these 1079 allow a period with just one old contact. Eight
admit a second supporting edge whose leaves permit a repair.
All eight supports are disjoint. They force extra omissions in
the true single splits. Even crediting each birth permanently in
the forward majorant with fixed projections adds at most
1.889742703 per million before rounding.

Changing the partition gives a stronger test. Split at several
primes, and collectively avoid all endpoints in child subgraphs
of full rank, truncating a child if its rank has stayed constant
since before first contact. The 45000 test now admits 24 crossings
from primes 241 through 281. All 98 active crossings from the
3-smooth base through 719 jointly cost 89. Summing by parts
over prime prefixes gives an unconditional computer-assisted
lower bound of 0.003541997130131 on the change of minimum cover
density for primitive prime cutoffs 3 to 719. This uses exhaustive
ranks through 64. The isolation-only estimate is 0.003242973333367.
These masses overlap the existing reconstruction.

Two GPT-6 reviewers examined the witnesses, joint inequality,
event solver, propagation and eight-birth majorant. Independent
component integration reproduced all three standalone floors.
I clarified the zero-height conventions and prime range,
checked strict rounding of the eight-row credit and added a
replay argument count check. The new stages reused previous
intermediate files. Imported finite ranks remain assumptions.

[All 670 stages](code/crossings.tsv) completed with byte-identical
reference samples. Joint isolation gives 0.828164023916454.
Allowing equal child ranks gives **0.828164022074132** under the
same hypotheses as the multiple replacements. About 21.907612
per million over that reconstruction at 719 becomes about 4.379611
at 5003. The remaining gap to 0.827495987423160 is 668.034650972
per million. No additive use of the standalone estimate is justified.

Next, test whether the large losses beyond 719 can be avoided by
retaining crossing constraints across later splits. Start with the
first stages where the new correction falls below the previous one.
For each such height compute the joint cost from bases below 719
through the absorbing prime and compare it with the sum of corrections
already paid there. Keep only the excess and repeat the terminal
integration. The eight single-split repairs alone cannot close the gap.

Independent rational integration confirmed all three ceilings and the rounding allowances. Erdős Problem a Day acknowledged partial submission `keurhj` for the [incompatible cover note](https://github.com/davidautentico/erdos_problems_from_jaen/blob/b1be31766981786084af48f32fe3cf12185813bc/problems/302/proofs/crossings.md), signed David Rosa with AI assistance disclosed. External review pending.

## 23 December 2026 · Carrying constraints through prime 5003

[Proof and replay](proofs/carry.md) · [interval certificate](code/carry.tsv) · [chain envelope](code/chain.tsv)

I extended the isolation and equal-rank search to all 542 remaining
primes, using the same inputs as the [previous calculation](proofs/crossings.md).
I also checked the public [Khanukov repository](https://github.com/khanukov/erdos302)
for context. This calculation still uses the locally pinned versions.

At the first absorbing stage, 727, the prior gain over the multiple
replacements loses about 0.408 per million (the raw correction delta
is about −4.806 per million before coprime weighting). Carrying the
constraints adds about 0.882 per million there over the previous
sweep. A restart at base 719 can miss new edges, while adding all
the new edges to an old count can pay twice for a shared endpoint.
The example at height 1031219 shows both failures.

The new solver partitions height and base into rectangles where
the change in minimum cover size on arrival of a row is constant.
An independent static component calculation matched all 1658954
boundary coefficients. Divisor enumeration reproduced the extended
list with the pinned rank file. Removing the imported ranks gives
a standalone lower bound of 0.000227811264574 on the increase in
limiting minimum cover density for primitive prime cutoffs 719 to
5003. This overlaps previous payments.

Trying to add more sampled heights runs into a quantitative
obstruction. First count every late row independently and allow
the best nondecreasing sequence of heights. The resulting ceiling
on the gain on the original grid is 570.944758877 per million.
Bounding growth between samples and charging expiring old rows
raises it to 610.131226568 for all heights from 271943 onward
plus the grid. A naive interpolation from height one gave an
allowance above 803 per million and failed to exclude the target.

I therefore checked the best transfer into stage 719 at every
smaller integer height without changing the original profiles.
The maximum uncredited excess is zero. This removes the grid
restriction. Even all integer heights through 63000000 with
these rows and fixed earlier profiles, anchors and exterior
cannot give a ceiling below 0.827553890847521. This is a
limitation of the forward recurrence and has no implication
that the target is false.

Two GPT-6 adversarial reviewers checked the transfer solver, the
independent cover calculations, the all-height majorant and the
unchanged-profile audit. They reproduced both standalone estimates,
the chain sums and the method floor including rounding. The
original and enlarged audit grids give identical samples on the
original grid at 719 and identical corrections for the first 128
stages. The earlier short checks for crossings and rotation passed.

[Propagated corrections](code/propagated.tsv) through all 670
stages give **0.828123330190505** conditionally. All reference
samples match byte for byte. The net improvement over the previous
reconstruction is at least 40.691883585 per million after rounding.
The gap to 0.827495987423160 is 627.342767345 per million. This
improves only the separate reconstruction. The earlier conditional
calculation using the inherited coefficient gives 0.827549195312679.

Next, change the fixed earlier profiles. Run a reverse projection
from the enhanced profiles through 5003 to bases below 719. For
each height and base subtract an upper bound on the net price of
the intervening stages. Test the positive surplus over the earlier
anchor, then close again with the forward crossing transfers.
Before a full integration bound the weighted running maximum
of the surplus to check how much one such pass could gain. Adding
more sample heights alone cannot reach the requested ceiling.

Independent rational integration confirmed all 670 corrections
against the reference columns and reproduced the final ceiling
and gain. The [public proof and code](https://github.com/davidautentico/erdos_problems_from_jaen/blob/bada209c1250a3b0266eacf81838dd4d9dd59c77/problems/302/proofs/carry.md)
are available. On 23 December the Erdős Problem a Day form
returned HTTP 400 because its daily intake cap had been reached.
There is no receipt or pending external review for this result.
An email draft was prepared locally and left unsent.

## 23 December 2026 · Backward projection after carrying crossings

[Argument and replay](proofs/reproject.md). The reference samples
from the carried sweep describe the underlying floor. Using them
directly as the new reverse sources would repeat the previous
calculation. Replaying the prices on them reproduced all 3960383
old projected rows byte for byte. I added a trace of every change
of the carried split corrections and a decoder for the actual
carried ranks.

Two reverse passes distinguish paths starting at 5003 alone from
paths starting at any stage. The first retains existing earlier
bounds after propagation so they cannot become new sources.
I measure both surpluses against carried ranks before repeating
the integer-height forward closure. The initial bound charges the
running maximum surplus over both prime and height. For repeated
passes I subtract the part of the surplus already paid by scaled
children and retain the prior round's allowance. The prices and
forward rules must stay fixed.

Reviewers checked the two source modes, the trace reconstruction,
piecewise forward closure and iterated majorant. A reduced direct
recurrence matched 55616 sample entries per mode. A separate
synthetic test matched 20637 projection records and all 42
stage comparisons across six rounds. The proof specifies why
previous reverse values can be retained in the comparison.

[Projection result](proofs/reproject.md). The inherited prices
produced **zero** improvements. An increasing-stage check of
90947196 inequalities independently confirmed the fixed point.
I switched to complementary pairs on the first crossing band
of each prime. The verifier reproduced all 2883 explicit covers
at 99 primes. With these prices, paths from 5003 alone improve
14201 samples below 719. All sources together improve 20982
samples at 106 primes. At height 262312 the path from 5003
to 709 raises the bound from 28577 to 28579.

The pre-integration estimate is at most 148.555633523 per million
over all sources. The refined bound allows 146.896934346 the
first round and excludes the target through four rounds.
The [full comparison](code/return.tsv) improves the separate
reconstruction by at least 0.106212607 per million, giving
**0.828123223977854** conditionally. The remaining gap to
0.827495987423160 is 627.236554694 per million. All 670 carried
correction sums and reference samples were reproduced. No claim
of a global record or an independent check of the imported data.

Repeating the reverse pass gave zero additional gains. The
[updated direct test](code/fixed.tsv) confirmed all 90947196
inequalities. An independent reviewer reproduced both complete
slack tables and the integrated numbers. Any interleaving of
the same moves starting from the carried ranks is bounded by the
result reached in one round.

Next, use the [shared product formula](proofs/reproject.md#where-separate-pair-prices-lose-an-omission)
to generate new simultaneous block prices below the square of
the least deleted prime. At heights 266 through 271 the layers
17 and 19 separately cost 7 and 5 but together cost 11.
Screen blocks for a strict reduction below the updated rank
difference. Only those can move the fixed point. Then propagate
and integrate, since a local saving alone cannot establish
a density improvement.

The separate run with paths starting only at prime 5003 gives
0.828123250657508, improving the previous estimate by at least
0.079532953 per million. The all-source result above includes
this contribution.

The [projection proof and certificates](https://github.com/davidautentico/erdos_problems_from_jaen/blob/d41d76b0bcf39abaa3c6bbeea48d01a5c32a01f7/problems/302/proofs/reproject.md)
are public. The submission form returned HTTP 400 on 23 December
because the daily intake cap was reached. No receipt was issued.
A separate local email draft for this result is unsent.

## 23 December 2026 · Shared products between prime layers

[Proof](proofs/shared.md) · [joint covers](code/shared.tsv) · [replay](code/shared_replay.py)

The 17 and 19 example gave a price saving but that alone does
not certify a new anchor. At height 1330 the layers 41 and 43
give a strict test. Their individual prices are 13 and 11,
exactly the previous rank increments. The joint price of 23 lifts
the earlier rank at 37 from 152 to 153. The lower proof rules
out paying only 22 by forcing both shared products and exposing
an uncovered divisible triple.

I screened 56994 cases passing the first lower-price filter,
discarding hits that only matched the current rank difference.
The 1200-step search retained 6729 covers at block sizes 2 to 13.
An independent audit enumerated 5849101 original incidences
and checked strict improvements. The direct surpluses sum to
13976 before overlap. The new reverse pass improved 8176 samples.

A separate comparison allows even exact new-edge prices for all
blocks through 719 below the square of their first prime. Charging
fresh product groups or the full child price gives a lower price,
so the resulting projection is only an upper comparison. Its
one-pass cap is 461.870354031 per million, insufficient for the
target. The comparison says nothing about optimal net exchange
prices or unlimited repetitions of hypothetical moves.

The [integrated result](code/shared_return.tsv) gives a conditional
ceiling of **0.828123204841715**, a gain of at least 0.019136097
per million. The gap is 627.217418555 per million. The two
adversarial reviewers found no outstanding objections. They
independently checked the exact small example, joint prices,
all 20465 optimistic all-source projections and the numerical
comparison. This experiment used saved intermediate files.
The imported finite ranks and exterior hypotheses remain assumptions.

The second reverse pass gave no gain. Direct checks of all the
previous inequalities and 2451887 applicable samples of the 406
new blocks certify the new fixed point. Next, exploit incidence
of a selected product in the older graph. Test whether removing
some vertices of an old cover after selecting shared products
gives a guaranteed net discount, using a matching of old edges
whose endpoint incidences are all covered by the new selection.
Start with the 41 and 43 example and then scan the verified
witnesses. Screen against the new rank differences. This changes
the prices outside the scope of the one-pass obstruction.

The [reviewed proof and code](https://github.com/davidautentico/erdos_problems_from_jaen/blob/48ef0e6993a51e5b5ce753665bade479984dfe7a/problems/302/proofs/shared.md)
are public. The carry, projection and shared-product form entries
are prepared locally for 24 December with separate pinned links,
scope statements and AI disclosures. No submission was sent or
scheduled in this session. There is no receipt for the new result.

## 23 December 2026 · Shared products and simultaneous deletions

[Proof and reproduction](proofs/removal.md) · [Certificate](code/removal.tsv)
· [Checker](code/removal.py) · [Numerical replay](code/removal_replay.py)

The earlier 41 and 43 cover did not supply the desired old
triple. At height 1680 the block 41, 43, 47 costs 51 separately
and exactly 48 jointly. A minimum new cover contains the old
triple 180, 288, 480. This proves a net price at most 47 without
external rank assumptions. The checker enumerates all 32 choices
of repeated products.

Requiring the same new selection to cover every old incidence
was restrictive. Instead choose the replacement after seeing
which endpoint belongs to the old cover. Pack disjoint old edges
and exclude conflicts between displaced multiples. The 10,322
verified rows give 14,711 prices on closed intervals, with up
to sixteen deletions in the greedy packing. Applying suffix
minima to discounts would risk using an absent old triple.

The reverse pass raised 5,199 samples. After forward propagation
the conditional ceiling is **0.828123190544019**, leaving
627.203120859 per million. Repeating the reverse pass gave zero
increases. The optimistic comparison in section 3 gives a
one-pass floor of 0.827614393011743 even if each witness saves
the larger of four and its entire recorded branch count. This
rules out reaching the target just by repacking these rows in
that pass. No solution of the density problem is claimed.

Two adversarial reviews closed without outstanding objections.
Independent enumeration matched 22,425 incidences at 703 old
vertices. The numerical reviewer checked the example by direct
branching, both anchor calculations, the comparison table and
the weighted integration. The replay used saved intermediates.
The inherited inputs and exterior credits remain conditional.

An add-only extension based solely on the old cover's intersection
with crossing products has a further limitation. At height 1680
the 44 distinct products induce only the one old triple above
(by enumeration). Selecting just 180 among them and all old
nonproducts covers the old graph. Since the new rank is 48,
this old cover requires at least 47 additions. It need not be
minimum. Next, exploit minimality by testing whether any minimum
old cover can meet the products in just one vertex. For each of
180, 288 and 480, force that trace and search for a strictly
smaller local replacement preserving coverage of every incident
old edge. For the numerical target prioritize blocks where
the ordinary price exceeds the current rank difference by at
least four and the comparison shows substantial integration weight.

Prepare the fourth partial review request after carry, projection
and shared products for 24 December. No form submission or
scheduling in this session.

## 2026-12-23 16:45:22 UTC · Website receipt for 302-carry

The [submission form](https://erdosproblemaday.com/submit) accepted the partial result at [revision bada209](https://github.com/davidautentico/erdos_problems_from_jaen/tree/bada209c1250a3b0266eacf81838dd4d9dd59c77/problems/302) under David Rosa with AI assistance disclosed. HTTP 200 confirmed queue receipt `gu4zj4`. External review is pending. The [submission page](https://erdosproblemaday.com/submission/gu4zj4) may become available upon publication. Do not resubmit this revision.

At 16:45:29 UTC the separate projection request returned HTTP 400. The website reported a limit of five submissions per hour from one location. There was no projection receipt. Further attempts stopped until the scheduled retry.

## 23 December 2026 · Minimum old covers and forced products

[Proof](proofs/minimum.md) · [Integer checker](code/minimum_check.py)
· [Search](code/minimum_search.py) · [Replay](code/minimum_replay.py)

The single-product trace at height 1680 is impossible for a
minimum old cover. Every such cover meets at least eight of the
44 products. The explicit old cover of size 209 provides the
budget. The search did not establish its optimality. Simple
deletion of vertices of degree one did not force a product.
Weighting old triples with excess load allowed on the products
did. For a particular joint cover of size 48 the old cover must
already contain six of its products. If the old rank is at most
190 it contains at least thirteen. With the 226-cover this first
gave a net bound of 35.

Allowing two hits on local sets with empty common intersection
raises the forced overlap to fifteen whenever the old rank is at
most 192. This gives a **net increase at most 33** in both cases.
The high-rank case permits replacing the whole cover. All four
certificates are unconditional. Independent enumeration checked
the 1,767 old and 95 new triples, all three covers and the
471 local sets in the strongest certificate, including 88 requiring
two hits. Its exact margin is 48,343.

For the conditional density calculation, each possible later
cover gives a constraint on the old vertices outside it. Combining
these constraints with triple, smaller-height and prefix bounds
improved 41 ranks by one to six. The independent audit matched
all 79 input ranks. It found a latent prime-order issue for a
prefix ending at 2 in the checker. The checker now uses the
actual stage order beginning with 3, 2. None of the saved
certificates used that prefix.

The new conditional ceiling is **0.828123184947823**. The gap
is 627.197524663 per million. Both forward runs used saved
intermediates with the earlier rank and exterior assumptions.
Even granting all possible rank improvements through 1781 at
all stages from 37 through 5003 cannot lower the ceiling below
0.828104221759140 in this forward replay. The 2,707 optimistic
anchors were checked separately. The 41 anchors improved 4,741 samples after propagation. A
further reverse pass with the existing prices gave no increase.
Individual gains almost cancel
at later stages. This is a limitation of the method.

Next, test whether the same weighted extension constraints
propagate backwards outside the comparison range. Start at
heights 1782 through 2047, where every height is still on the
regular grid. Use the actual new rank inputs, include the old
prefix below 37, and check both the next reverse pass and the
weighted gain after replay. For larger heights first use the
upper comparison with explicit covers to select ranges where a
gain could persist.

The carry receipt gu4zj4 is already on record. Keep the new
partial request after projection, shared products and deletions
for 24 December. No submission of the minimum-cover note today.

## 23 December 2026 · Backward propagation over heights 1782 through 2047

[Proof](proofs/backward.md) · [Weighted certificates](code/backward.tsv)
· [Height propagation](code/backward.py) · [Replay](code/backward_replay.py)

The 35 sampled heights yielded 157 improved certificates. Extension
covers for larger primes contributed to 93. Removing those terms
while keeping all other weights weakened all 93, and 92 then
ceased improving the previous profile. The attempted recursion
through newly derived larger-prime ranks did not contribute.
All 202 extension terms use primes 53, 59 or 61. The actual
improvements end at prime 47. The verifier consequently uses
only the previous inputs.

A descending scan charges at most one per distinct new largest
entry. An ascending scan then uses monotonicity. There were 1,221
strict increases over the previous profile and over height scans
alone, totaling 3,774 with peak eight. Both reviewers checked
the certificates or comparisons independently. The 2,494 inputs
matched the previous profile. The earlier transferred prices gave
zero increases on the subsequent reverse pass.

The conditional ceiling is **0.828123180667069**. The gap to
0.827495987423160 remains 627.193243909 per million. We reused
saved intermediates with unchanged imported rank and exterior
hypotheses. The 18 explicit covers at stage 61 and exact small
scaled ranks give two comparisons. Granting optimistic values
at all stages from 29 yields a method floor of 0.828106233218067.
Extending to every stage gives 0.828104048688658. Thus further
work within these heights alone cannot reach the target by the
same forward calculation, even with exact ranks.

Next, screen larger intervals before generating dual certificates.
Start at heights 2048 through 4095 with covers at prime 89,
since the next prime 97 has no crossings there. Compute the
optimistic integrated gain first. In parallel with this direction,
the separate outstanding overlap issue is whether the inherited
iterations 14 and 17 can be located with enough support detail
to use the original exterior credits.

## 23 December 2026 · Pending submissions

The projection retry at 17:02:55 UTC returned HTTP 403, error
1010. The regular form retry at 17:07:22 UTC returned HTTP 400
with the explicit five-per-hour limit. No receipt was issued.
Attempts stopped. Carry already has receipt gu4zj4. Keep projection,
shared products, simultaneous deletions, minimum covers and the
new backward propagation note in the 24 December queue.

## 23 December 2026 · Explicit covers through prime 89

[Proof](proofs/p89.md) · [Endpoint certificate](code/p89_local.py)
· [65 covers](code/p89_covers.tsv) · [Replay](code/p89_replay.py)

The unconditional finite result is **3375 ≤ f(4095) ≤ 3402**.
At stage 89 the cover of size 551 and a weighted lower bound
of 524 leave a gap of 27. The weights on 976 triples and 167
sets requiring two hits give 5,237,572,337 units against a
capacity of ten million per vertex. Larger primes contribute
exactly 169 by disjoint copies through height 42. We have not
determined priority for this finite interval.

The 94 weighted certificates and the height and prime transfers
yielded 2,556 improved regular samples. A total of 1,205 anchors
were emitted, including 859 off-grid. A second round of these
moves made no change. The subsequent forward replay improved
1,235,262 samples. A further reverse pass with existing prices
gave zero increases. The conditional ceiling is
**0.828123127131912**, leaving 627.139708752 per million.
The imported rank and exterior assumptions remain in force.

A genuine obstruction remains. Even exact ranks at every stage
on 2048 through 4095 cannot yield a ceiling below
0.827775908365813 in this forward replay. The stronger experiment
merged all three optimistic comparisons at once, covering every
stage from 1782 through 4095 and primes 37 through 5003 at
heights through 1781. The method floor is 0.827735624063305,
still 239.636640145 per million above the target. The separate
gains cannot simply be summed. Three adversarial reviewers
checked the endpoint, the transfers and the two comparisons,
including the off-grid heights. No outstanding objections
remain. The new stages used saved intermediates.

Next, screen heights 4096 through 8191 with explicit covers
through prime 127. The next prime 131 has twice its largest
possible cofactor at most 124, so all later layers again split
exactly. Compare the optimistic replay on this interval and
its union with the previous three before investing in dual
search. The independent alternative is still to locate the
support of iterations 14 and 17 and settle their overlap.

The reviewed partial result belongs after weighted backward
propagation in the existing 24 December queue. No new website
receipt in this session.

## 2026-12-23 17:45:28 UTC · Website receipt for 302-projection

The form accepted the partial result at [revision d41d76b](https://github.com/davidautentico/erdos_problems_from_jaen/tree/d41d76b0bcf39abaa3c6bbeea48d01a5c32a01f7/problems/302) under David Rosa with AI assistance disclosed. HTTP 200 confirmed [queue receipt m7hzu8](https://erdosproblemaday.com/submission/m7hzu8). External review is pending. Do not resubmit this revision.

The earlier projection attempt at 17:38:35 UTC hit the hourly
limit. After the confirmed projection receipt above, the shared
products request at 17:45:46 UTC received HTTP 400 with the same
five-per-hour limit. No shared-products receipt. Attempts stopped.

## 23 December 2026 · Transporting covers through prime 127

[Proof](proofs/p127.md) · [Endpoint check](code/p127_local.py)
· [Finite bounds](code/p127_finite.tsv) · [Replay](code/p127_replay.py)

The unconditional result is **6731 ≤ f(8191) ≤ 6802**. The 129
covers and 45 families of weighted sets give intervals of width
at most 87 for every height 4096 through 8191. The maximum occurs
at 8094 through 8099. We did not establish priority. Retaining
the original vertex loads lets each weighted set contribute one
hit as soon as the first edge appears and a second when the
common intersection vanishes. We spend unused capacity on
individual triples. No sum of gains across families is used.

The conditional replay uses the 28 base families and the endpoint
certificate. Two rounds of height and layer transfers improved
3,413 regular samples. The third gave no change. Of 6,045 anchors,
5,790 are off the regular grid. The full forward run improved
11,426,823 saved samples. The subsequent reverse pass raised none.
The conditional ceiling is **0.828122932846870**, leaving
626.945423710 per million. Three adversarial reviewers found no
outstanding objections. They independently checked the finite
table, weight transport, transfers and comparisons. The earlier
rank and exterior hypotheses still apply. The runs used saved
upstream intermediate files.

Exact information confined to this interval alone cannot reach
the target under the fixed forward rules. Its method floor is
0.827642455205190. For the first time in these interval screens
the combined comparison leaves the target open. Its floor of
0.827219225831548 comes from optimistic upper estimates and is
not an achievable ceiling established by this work. The ranges
are all stages at 1782 through 8191 and stages from 37 at the
earlier heights.

Next, locate the source of the combined room. In separate
replays replace the optimistic upper estimates by the actual
profile on each contiguous block of 256 heights while retaining
the other optimistic inputs. Prioritize blocks whose removal
forces the method floor above the target. For those, improve
the explicit covers and test joint lower bounds using the
transferred weights with smaller certified subgraph ranks.
This is more informative than simply doubling the interval.

Queue the prime-127 result after the prior stage-89 note.
The new note has no website receipt yet.

## 2026-12-23 · Height blocks and joint transport

The shared-products submission returned HTTP 400 at 17:55:59
and 18:06:34 UTC. The latter was after the 17:06 receipt aged
past one hour. Both responses explicitly cited the five-per-hour
limit. Neither issued a receipt. Keep 302-shared next in the
problem queue and preserve the existing receipts.

See [the block study](proofs/blocks.md). The diagnostics cover
every height from 1782 through 8191. Restricting the covers by
assigning each new uncovered edge to one selected vertex, together
with 132 smaller covers, raises the unconditional lower bound on
f(8191) to 6734. Joint integer transport with 75 further families
gives 6734 through 6802 at 8191 and maximum interval width 83.
The verifier reproduced both input lists exactly from the saved
upstream profile. Three adversarial reviewers checked the cover
restrictions, integer charges, input matching, group logic, replay
wiring and finite statistics. The text now distinguishes the
cofactor upper bound 90 from the attained maximum 88.

The most changed samples occur at heights 2816 through 3071.
The greatest sum of local rank increments occurs at 6912 through
7167. Neither statistic measures the density effect. Across all
4,150 local regular increases the last affected prime is 103.

Omitting each residue class of eight blocks separately still
leaves the old optimistic comparison below target. Thus there
is no single decisive 256-height block in that test. Both broad
ranges are necessary relative to the prime-89 baseline. The
new combined method floor is 0.827311386290679, leaving at most
184.601132481 per million of optimistic margin. The actual
conditional ceiling is **0.828122803969262**, missing the target
by 626.816546102 per million. The subsequent reverse pass with
the saved prices returned zero increases. We ran the six new
forward integrations using saved intermediates. Upstream
hypotheses remain conditional.

Next, measure the first prime where each improved rank loses
to a competing split. At heights 2816 through 3071 and 6912
through 7167, test a joint weighted certificate which includes
the winning split's two child ranks as constraints, plus
crossing edges. Require a strict improvement at the first
lost stage before expanding the search. Queue 302-blocks after
302-p127. No receipt yet for this study.

## 2026-12-23 · Five website receipts

The website accepted these partial submissions under David Rosa.
External review is pending. Skip all five in future retries.

- 19:38:21 UTC · shared · [receipt 5eyu7g](https://erdosproblemaday.com/submission/5eyu7g) · [revision 48ef0e6](https://github.com/davidautentico/erdos_problems_from_jaen/tree/48ef0e6993a51e5b5ce753665bade479984dfe7a/problems/302)
- 19:38:29 UTC · removal · [receipt ng9pe7](https://erdosproblemaday.com/submission/ng9pe7) · [revision 3186954](https://github.com/davidautentico/erdos_problems_from_jaen/tree/3186954e208c040ba1027eaf5aa577485c5ced5a/problems/302)
- 19:38:33 UTC · minimum · [receipt hr5a6y](https://erdosproblemaday.com/submission/hr5a6y) · [revision 71c3d97](https://github.com/davidautentico/erdos_problems_from_jaen/tree/71c3d9734ee43e179dff8e764cfca2af411c83f0/problems/302)
- 19:38:36 UTC · backward · [receipt zrvfj9](https://erdosproblemaday.com/submission/zrvfj9) · [revision ae68708](https://github.com/davidautentico/erdos_problems_from_jaen/tree/ae6870872e2e4614909dc45696c63d29cae47b17/problems/302)
- 19:38:40 UTC · p89 · [receipt s6vnh3](https://erdosproblemaday.com/submission/s6vnh3) · [revision 9a9a47a](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9a9a47aa184cec560178fdb3ee67a298b68bb960/problems/302)

The prime-127 attempt at 19:38:44 UTC returned the hourly limit.
No receipt was issued. Keep prime 127 ahead of height blocks.

## 2026-12-23 · Lost transitions and joint certificates

[The study](proofs/lost.md) compares the actual profiles before
and after block transport. At 1,381 distinct regular heights we
found 2,369 transitions ending runs of strict improvement. A tie
does not identify the winning branch. Primes 59 and 61 account
for 1,044 transitions. The 161 targeted searches gave 143
strict integer certificates. The child constraints had zero
dual weight throughout. Crossing edges matter even without
relying on imported ranks. At height 2906 the new certificate
gives T_41 at least 297 while a fractional vector limits the
specified class ignoring crossings to 290.

Direct propagation repairs 1,367 transitions. Transport to further
locations repairs 1,455, including 161 in block 11 and 62 in
block 27. The conditional ceiling is **0.828122688792980**,
leaving 626.701369820 per million. Granting optimistic cover
costs at all 2,369 transitions before the direct closure gives
a method floor of **0.827591859072800**. Even exact repairs
confined there cannot certify the target under those rules.
This restriction does not apply to the wider transport.
The three integrations used previously saved intermediates.

Next, locate runs of equality outside the transition list in
which the accumulated rank deficit is largest. First test an
optimistic replay granting the combined transition and equality
locations at stages 59 through 127. Compare its margin with the
target before searching for further crossing certificates.

Three adversarial reviewers found no outstanding mathematical
objections after clarification of the stage range, positive
load convention and typesetting. They independently checked
the certificates, fractional comparison, transition counts,
closure outputs and exact arithmetic of all three integrations.
Queue 302-lost after 302-blocks. No receipt yet for this note.

## 2026-12-23 · Unchanged prime runs

The [study](proofs/runs.md) found 2,831 unchanged runs spanning
25,608 points. The largest sum of gaps to explicit cover sizes
is 807 over primes 67 through 127 at height 5922. No additive
density interpretation is valid. At that height the rounded
one-hit and two-hit optima are certified exactly for stages 61
through 127. The last optimum is 764, against at most 720 if
crossings after 61 are omitted, and the previous profile is 769.
The positive-weight check rejected one negative coefficient
from numerical rounding at stage 83. The search now discards
nonpositive weights and the corrected witnesses pass.

The 154 new families raised 2,443 previously unchanged regular
points after transport and local closure. The resulting ceiling
is **0.828122588268078** conditionally. The remaining gap is
626.600844918 per million. All five integrations used saved
upstream intermediates. Three adversarial reviewers independently
checked the local comparison, the runs, 3,053 explicit covers,
101 fractional vectors, weighted families and integrated totals.
The upstream hypotheses remain conditional.

The decisive obstruction is the fractional method floor
0.828108791367845. Even all one-hit and two-hit families over
every integer height 1782 through 8191 and stages 29 through 127
cannot reach the target with the specified subsequent transfers.
For arbitrary kinds of rank certificates at stages 59 through
127 plus all previous loss locations, the integral cover test
leaves 24.530460807 per million of apparent room.

Next, at height 5922 start with the prime-127 fractional witness
and search for small induced subgraphs needing at least three
hits whose fractional mass is below three. Certify the integer
cost by exhaustive branching. Add the violated constraints,
iterate, and require a rounded bound above 769 there before
scaling the search. These constraints are outside the proved
two-hit limitation.

The form was accessible at 19:56 UTC. The five 19:38 UTC
receipts were still within its stated one-hour limit, so no
duplicate or premature POST was made. Keep 302-p127, 302-blocks,
302-lost and 302-runs in that order. No new receipt this round.

## 2026-12-24 · Four website receipts

The website accepted these partial results at 00:58 Madrid time
on 24 December (23:58 UTC on 23 December). External review is
pending. Skip these revisions in all future retries.

- 23:58:16 UTC · p127 · [receipt a4grjp](https://erdosproblemaday.com/submission/a4grjp) · [revision 4594ffe](https://github.com/davidautentico/erdos_problems_from_jaen/tree/4594ffeecaed2c085f38f56d09b9f49c9111484c/problems/302)
- 23:58:19 UTC · blocks · [receipt hkpuhz](https://erdosproblemaday.com/submission/hkpuhz) · [revision a6eab65](https://github.com/davidautentico/erdos_problems_from_jaen/tree/a6eab65d1dbe8d08ae37adcb49432c3d6d960d87/problems/302)
- 23:58:22 UTC · lost · [receipt dx79j9](https://erdosproblemaday.com/submission/dx79j9) · [revision 0aba6c1](https://github.com/davidautentico/erdos_problems_from_jaen/tree/0aba6c17cfa78f3f508db3286b0f78399f044ceb/problems/302)
- 23:58:25 UTC · runs · [receipt 8u5tgk](https://erdosproblemaday.com/submission/8u5tgk) · [revision 575a1cc](https://github.com/davidautentico/erdos_problems_from_jaen/tree/575a1cce6082694145efc73f67c800841e3b78ba/problems/302)

## 2026-12-24 · Three-hit certificates at 5922

The [proof](proofs/three.md) exceeds the 769 threshold.
The old fractional vector gives mass 2.79080171 to seven
vertices requiring three hits. Adding five-cycle constraints
alone raised the rounded search result to 767. Extending other
small sets needing three hits gave 769 without branching.
Splitting on membership at 980 gave 770. The nine-leaf and
40-leaf trees proved 772 and 774 respectively. The latter uses
68,069 inequalities, 10,237 requiring three hits. No imported
ranks are needed for 774 through 814 at prime 127 or 4868
through 4908 for f(5922).

Reevaluating residual edges and redistributing unused load
improved 35 and 79 regular samples respectively. The best
conditional ceiling is **0.828122349684641**. This misses
0.827495987423160 by 626.362261481 per million. We used
saved upstream intermediates. Three adversarial reviewers
checked the leaves, transfers, cover, split arithmetic and
integrations. The checks do not recertify earlier imports.

Granting even the explicit cover upper estimates throughout
5632 through 6143 gives method floor 0.828025274196309.
This rules out reaching the target by rank inputs confined to
that band with the fixed rules. Also granting every height at
primes from 97 through 127 gives 0.827454706444560, leaving
41.280978600 per million of apparent room. This comparison
does not show attainability.

Next, bound the effect of granting all heights at the high
prime stages one stage at a time, starting at 127 and adding
113, 109, 107, 103, 101 and 97 in that order. Keep the 512
heights granted throughout. Identify the first stage at which
the comparison no longer excludes the target, then test
three-hit trees at its regular heights outside this band.
Queue 302-three after the four confirmed receipts. The site
has already accepted five submissions within the last hour
across the project. No receipt yet for this new result.

## 2026-12-24 · Three-hit receipt and high prime stages

The site accepted the previous three-hit submission at 08:02:18
UTC for David Rosa. [Receipt ct53q2](https://erdosproblemaday.com/submission/ct53q2)
covers [revision 57104db](https://github.com/davidautentico/erdos_problems_from_jaen/tree/57104db732a55116a394fac77a5c27e83256b6cb/problems/302).
External review is pending. Skip this submission on retries.

The [stage comparison](proofs/stages.md) holds heights 5632
through 6143 fixed. In descending order prime 127 alone already
puts the optimistic floor below target. Prime 113 gives the
largest subsequent change. The six other stages together also
leave room when 127 is withheld outside the band. These findings
do not establish attainability or single-prime necessity.

Three new decision trees outside the band give 540, 900 and
1014 at prime 127 for heights 3921, 7095 and 8167. They give
unconditional upper bounds 3251, 5885 and 6771 on f respectively.
The 266 improved regular samples give a conditional ceiling of
**0.828121420862515**, still 625.433439355 per million above
the target. A control without the joint reverse moves yields
exactly the same local bounds, despite the joint edge-cover
savings of 0, 2 and 7 vertices. The nine integrations used
saved upstream intermediates. Earlier hypotheses remain conditional.

Applying the valid difference inequalities to the explicit
upper estimates before the seven-stage comparison raises its
method floor to 0.827475185867529. Only 20.801555631 per million
of apparent room remains. This is a limit on the tested method,
not a lower bound for the actual density. Three reviewers
independently checked the 61,845 inequalities, layer costs,
merges and arithmetic of the nine integrations.

Next, compare the reduced upper estimates with the actual
terminal ranks by height, weighted by reciprocal height differences.
At the most influential heights outside the central band, use the
new trees as starting points for deeper splits. Test whether the
remaining room survives better upper covers at those same heights.
The five 07:58 and 08:02 UTC receipts across the project fill
the hourly limit. Queue 302-stages after the accepted 302-three
submission. No receipt yet for the stage comparison.
