# Erdős problems from Jaén

Each directory follows the numbering of the [Erdős Problems catalogue](https://www.erdosproblems.com/) and contains the problem statement, research log, proofs and experiments. Write new material in English.

## Index

| Problem | Research |
| --- | --- |
| [307 · Products of sums of reciprocals of primes](problems/307/README.md) | [Log](problems/307/RESEARCH.md) |
| [302 · Sums of two unit fractions](problems/302/README.md) | [Log](problems/302/RESEARCH.md) |
| [142 · Sets without arithmetic progressions](problems/142/README.md) | [Log](problems/142/RESEARCH.md) |
| [287 · Denominator gaps in Egyptian fractions](problems/287/README.md) | [Log](problems/287/RESEARCH.md) |
| [1186 · Monochromatic arithmetic progressions](problems/1186/README.md) | [Log](problems/1186/RESEARCH.md) |

## Resume an investigation

Read the problem overview and the latest entry in its research log. Each log records sources, unsuccessful approaches, review objections and next steps. For previous work on #307, start with [its log](problems/307/RESEARCH.md).

## Add a problem

Run this command from the repository root with the problem number and a short title.

```sh
python3 new_problem.py 123 "Short title"
```

The command adds an index entry and creates the following files without overwriting existing problems.

```text
problems/123/
├── README.md      Statement, status and links to results
├── RESEARCH.md    Chronological research log
├── proofs/        Proofs and mathematical notes
└── code/          Reproducible experiments and checks
```

Keep each overview up to date. Link to the corresponding Git revision when citing a submission.
