# A joint-hit obstruction on 91 positions

David Rosa · Partial result on Erdős #1186 · 23 December 2026

Use the [55 labels](labels.md) of five-term tests. Divide each
point by the largest power of 11 dividing the positive step, take
floors and reduce modulo 11. The resulting set is identified by its
step $s$ up to sign and middle residue $c$, with file number
$11(s-1)+c+1$. Primary tests have step prime to 11.

**Theorem.** For every pair of distinct labels $I,J$ there are
primary tests $P,Q$ of those respective labels in $[91]$ such that
in every two-coloring
$$
  H_P H_Q\le \sum_{T:\ L(T)\notin\{I,J\}} H_T.
$$
Here $H_T$ indicates a monochromatic test and the sum includes all
steps in $[91]$. In other words, the two selected hits force at
least one hit at a third label. The conclusion persists on longer
intervals starting at 1, just by restriction.

In particular no distribution of actual colorings supported on
these two labels can give **every** primary test of the two labels
positive probability and pairwise independence between labels.
This holds even with unequal probabilities and arbitrary within-label
correlations. If both marginals of the displayed tests are at least
$p$ and they are independent, the expected number of hits off the
pair is at least $p^2$. No independence is needed for the displayed
pointwise inequality.

This separates the [eleven-test construction](mixed.md) from
a single law on the whole interval. For instance, on $[178]$ every
primary test belongs to a length-178 host at relative step at most
44. For each of the 110 pairs in that construction, every family
of eleven tests admits the specified moments, but already the
tests in the first 91 positions cannot share a coloring law with
those moments. The theorem does not assert that 91 is minimal.
For what happens without any probability assumptions see the
[whole-interval classification](label_pairs.md).

## Proof and certificate

For 1,210 of the 1,485 pairs, [§3 of the classification](labels.md#3-exact-classification-on-three-tests)
supplies two intersecting primary tests whose union contains a test
of a third label. Its explicit realization lies in $[91]$.
This directly proves the inequality in those cases.

For the other 275 pairs, each line of
[the certificate](../code/label-conflicts.txt) has six integers
$i,j,a,d,b,e$. The targets are the tests with starts $a,b$ and
steps $d,e$. The [checker](../code/label_conflicts.cpp) generates
all pairs of the six remaining types. It deletes each pair exactly
once on reading its line and verifies both target labels and ranges.

There are 990 tests, since $\sum_{d=1}^{22}(91-4d)=990$.
List each test with a label outside the pair at each of its five
points. Such a test must see both colors in a counterexample.
Color the first target red by symmetry. Try red for the second
and also blue if it is disjoint from the first.

Whenever a position receives a color, inspect each listed test
through it. A test seeing both colors needs no further work. If
all colored points agree, reject when none is free, and when
one is free assign it the other color. Queue every newly assigned
position for the same inspection. Each forced assignment is
necessary. Once the queue is empty, choose the first uncolored
point and branch on both colors. A complete assignment would
contradict the certificate. Every forbidden test is inspected
after its last assignment. The recursion thus excludes all
possible counterexamples. All 275 lines pass with 35,279,607
recursive calls in total.

For discovery, list primary target pairs and try first those
leaving the fewest unassigned positions after propagation in
the worse of the two color choices. Treat a contradicted branch
as having zero free positions. The order affects only discovery.
The certificate needs just one pair of targets per line.

From the repository root, use Python 3.10 or later and C++17 with
unsigned 128-bit integers.

```sh
python3 -B problems/1186/code/labels.py
c++ -O3 -std=c++17 problems/1186/code/label_conflicts.cpp -o /tmp/conflicts1186
/tmp/conflicts1186 < problems/1186/code/label-conflicts.txt
```

These checks do not use the long search at length 178.
