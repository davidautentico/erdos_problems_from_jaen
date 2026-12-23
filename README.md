# Erdős problems from Jaén

This repository collects research notes, proofs and reproducible experiments on questions in number theory and combinatorics from the [Erdős Problems catalogue](https://www.erdosproblems.com/). The work includes AI-assisted research with OpenAI Codex.

**All six investigations have partial results.** Each problem title links to the original question, the scope of the results and instructions for reproducing them. The research logs also record failed approaches, corrections and open questions.

## Problem index

| Problem | Research |
| --- | --- |
| [142 · Sets without arithmetic progressions](problems/142/README.md) | [Counting argument](problems/142/proofs/counting-addendum.md) · [Exact thresholds](problems/142/proofs/exact-diagonal.md) · [Log](problems/142/RESEARCH.md) |
| [287 · Denominator gaps in Egyptian fractions](problems/287/README.md) | [Missing pairs](problems/287/proofs/packing.md) · [Odd and even deletions](problems/287/proofs/parity.md) · [Log](problems/287/RESEARCH.md) |
| [302 · Sums of two unit fractions](problems/302/README.md) | [Convergence rate](problems/302/proofs/rate.md) · [Overlap audit](problems/302/proofs/overlap.md) · [Log](problems/302/RESEARCH.md) |
| [307 · Products of sums of reciprocals of primes](problems/307/README.md) | [Product bound](problems/307/proofs/product.md) · [Congruence tests](problems/307/proofs/simultaneous.md) · [Log](problems/307/RESEARCH.md) |
| [693 · Gaps between integers with a divisor in (n, 2n)](problems/693/README.md) | [Square-root bound](problems/693/proofs/gaps.md) · [Log](problems/693/RESEARCH.md) |
| [1186 · Monochromatic arithmetic progressions](problems/1186/README.md) | [Upper bound](problems/1186/proofs/bound.md) · [Length-four bound](problems/1186/proofs/chains.md) · [Log](problems/1186/RESEARCH.md) |

## What the results tell us

- **#142.** For certain composite lengths $k$ close to a prime, the notes determine the first interval where $k-1$ points cannot meet every $k$-term progression. For $k=352$ that interval has 122,502 points. The asymptotic size of the largest progression-free set for fixed $k$ remains open.
- **#287.** Must consecutive denominators in a sum of distinct unit fractions equal to one have at least one gap of three or more? For sufficiently large final denominators, the argument using Peng’s estimates forces many disjoint pairs of consecutive integers to be absent. A finite range remains unresolved.
- **#302.** How dense can a set be if it avoids $1/a=1/b+1/c$ for distinct members? The notes give an explicit rate of convergence to the limiting density. Its exact value remains unknown. Some numerical bounds depend on external computations, and the overlap audit explains which contributions can safely be combined.
- **#307.** Can two finite sums of reciprocals of primes multiply to one? Under the hypotheses in the note, three congruence tests together are equivalent to the product equation. The remaining challenge is to show that at least one test must fail or to find a solution.
- **#693.** Below $n^2$, consecutive integers with a divisor strictly between $n$ and $2n$ have gaps at most $3\sqrt n$ for $n\ge256$. For higher fixed powers the proof gives sublinear bounds. A bound by an absolute power of $\log n$ remains open.
- **#1186.** In any two-coloring of the first $n$ positive integers, the minimum number of monochromatic four-term progressions divided by $n^2$ has limit inferior greater than $1/300$. The proof is computer-assisted. The notes also explain why the same approach using powers of two runs into trouble at length five. The order of magnitude for growing lengths remains open.

Submission and review records refer to specific revisions. An AI review is separate from human peer review. Check the linked note for assumptions, imported computations and the scope of each verification.

## Reproduce a result

From the repository root, try these two small checks with Python 3.9 or later. Both use only the standard library.

```sh
python3 problems/142/code/check.py
python3 problems/302/code/check.py
```

The first prints the exact thresholds 12, 28 and 52 for lengths 4, 6 and 8. The second compares two ways of computing the maximum set size through $N=48$. Its final line, `48 41`, means that 41 elements can be kept and no larger set works.

These checks cover finite cases. For a full reproduction, follow the relevant problem overview. Some experiments require C++17 with 128-bit integer support. The two verifiers for the [length-four proof](problems/1186/README.md#reproduction) require NumPy. Keep assertions enabled when running checks.

## Repository layout

Each directory under [`problems/`](problems/) uses the catalogue number.

```text
problems/<number>/
├── README.md      Statement, results, submissions and reproduction instructions
├── RESEARCH.md    Chronological log of sources, attempts, objections and next steps
├── proofs/        Mathematical arguments and supporting notes
└── code/          Programs, verification scripts and saved data
```

## Contribute

Read the problem overview and the latest relevant log entry first. Some early entries in the [#307 log](problems/307/RESEARCH.md) are in Spanish.

Useful contributions include checking a proof step, finding a counterexample, reproducing a computation independently or identifying earlier work. For example, the [#307 review](problems/307/RESEARCH.md#22-december-2026--external-review-of-the-defect-note) identifies two arguments that still need independent verification. The [#1186 log](problems/1186/RESEARCH.md#current-obstruction-and-next-experiment) proposes an experiment with overlapping progressions at length five.

When opening a pull request, include the problem number and summarize what changed and what remains unresolved.

1. Put mathematical arguments in `proofs/`. State the hypotheses, cite prior work and distinguish proved claims from conjectures and numerical evidence.
2. Put experiments in `code/`. Document the command, dependencies, input range and expected output. Explain what the check establishes and which inputs it assumes.
3. Append a dated entry to `RESEARCH.md`, including unsuccessful attempts that others might repeat. Update the problem overview with links to new results and checks. When recording a submission, link to the exact Git revision reviewed or submitted.

### Add a problem

Check the catalogue number and the index first. From the repository root, run [`new_problem.py`](new_problem.py) with a positive number and a short title, replacing the example values below.

```sh
python3 new_problem.py 123 "Short title"
```

The script creates the directory structure above and appends a row to the index. It refuses to overwrite an existing problem. Verify the statement against the catalogue, fill in the generated overview and start the log with your sources.
