# Erdős 1186 · Research log

[Overview](README.md) · [Proof](proofs/bound.md) · [Checks](code/check.py)

## 2026-12-22 · Selection and scope

The [board](https://erdosproblemaday.com/problem/1186) and
[teorth database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
both listed 1186 as open. We excluded existing directories 142, 287, 302
and 307. The open label alone was unreliable. For example, we set aside
319 after finding [an asymptotic solution](https://hexagonmath.org/pdf/2611.00781v1)
and 272 after finding [a claimed exact determination](https://zenodo.org/records/25211062).
We chose 1186 for the concrete opportunity to improve a bound for all
large lengths with a checkable probabilistic argument. No objective
difficulty ranking is assumed.

The [original entry](https://www.erdosproblems.com/1186) cites Erdős
[Er80, p. 93]. The random benchmark is $1/((k-1)2^k)$.
[Parrilo, Robertson and Saracino](https://arxiv.org/abs/math/0609532)
studied length three. The tracker covers [Toledo's claim](https://erdosproblemaday.com/day/1186-toledo-delta-3-equals-117-over-2192-refereed)
and [Dano's December submission](https://erdosproblemaday.com/submission/mj72zs)
on length four and other fixed lengths. We found no matching general
bounds. Searches cannot establish priority.

## 2026-12-22 · Construction

1. Repeating the coloring from Theorem 6.3 of
   [OpenAI, September 2026](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf)
   immediately gives the exponent constant $10^{-5}$. That transfer
   alone contributes no new construction.
2. A global union bound for all affine signatures charges the entire
   first partition against the sparse flip budget. With the new parameters
   the available word estimate is too large. Instead fix one label,
   recover a rational approximation from a repeated visit and count
   nearby words. Apply a local lemma a second time to exceptional events.
3. A single norm center permits pairs symmetric about a projection,
   reducing the guaranteed number of independent flips. Randomizing
   centers separately for coarse boxes resolves this for ordinary
   progressions. Refining near every coarse boundary keeps the exceptional
   progressions within one box so their band sequence remains quadratic.
4. Requiring no ordinary survivors would cost a union bound over all
   starts and steps. For multiplicity we only need their conditional
   expectation. For the shorter van der Waerden interval we can afford
   the union bound. Random unit dilations alone would not give uniform
   steps on the prime-power group.

## 2026-12-22 · Finite diagnostics

Python 3.12 checked 628 progressions with $k=7,D=2,H=2,q=2^{61}-1$,
including forced returns and cut hits. These are toy parameters.
The program uses dyadic shells with the same width inequality as the
geometric mesh. There were 130 words without repeats, 240 confined
repeats and 258 rotating repeats. The checks include exact separation,
return orders, affine lifts and quadratic bands. Exhaustive enumeration
gave $A(9;3)=1$. On $[101]$ the restricted host count was 212 with
maximum multiplicity seven. None of these data prove the theorem.

## 2026-12-22 · Review and open issue

Codex (GPT-6) developed the proof and wrote and ran the diagnostics.
A separate GPT-6 subagent read the draft adversarially. It identified a
missing factor of two for a monochromatic exceptional word. Section 5 now
indexes events separately by target color. The referee reread the correction
and the added comparison in §6 and reported no outstanding objection.
This is internal AI review. No human verification or priority is claimed.

The obstruction is on the lower side. Even a lower bound of the form
$2(k-1)\delta_k\ge k^{-Ck}$ would exclude cyclic avoidance above
$k^{Ck}$. Restricted dilation averaging still requires control of the
finite forcing length. Next, try a direct supersaturation inequality for
ordinary intervals by optimizing weights on host steps in §6 and track
explicitly where a finite forcing input is needed.

## 2026-12-22 · Publication and receipt

The public proof and code matched the local files byte for byte at
[9f4d599](https://github.com/davidautentico/erdos_problems_from_jaen/tree/9f4d5992c67ce6f57ae28348aeed94adf60706a1/problems/1186).
Erdős Problem a Day returned HTTP 200 and confirmed that submission
[yjakrp](https://erdosproblemaday.com/submission/yjakrp) was queued as
a partial result under David Rosa with AI involvement disclosed. The
verdict is pending. Check for objections before citing external review.
