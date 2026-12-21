"""Create a problem directory and register it in the index."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int)
    parser.add_argument("title")
    args = parser.parse_args()
    number = args.number
    title = " ".join(args.title.split())
    if number < 1 or not title:
        parser.error("Provide a positive number and a nonempty title.")

    root = Path(__file__).resolve().parent
    index = root / "README.md"
    folder = root / "problems" / str(number)
    path = folder.relative_to(root).as_posix()
    content = index.read_text(encoding="utf-8")
    if folder.exists() or f"({path}/README.md)" in content:
        parser.error(f"Problem {number} already exists.")
    header, separator, rest = content.partition("| --- | --- |\n")
    rows, gap, footer = rest.partition("\n\n")
    if not separator or not gap:
        parser.error("Index table missing in README.md.")

    folder.mkdir(parents=True)
    for name in ("proofs", "code"):
        (folder / name).mkdir()
        (folder / name / ".gitkeep").touch()
    (folder / "README.md").write_text(f"""# Erdős {number} · {title}

[Index](../../README.md) · [Original statement](https://www.erdosproblems.com/{number}) · [Research log](RESEARCH.md)

## Statement

Awaiting verification.

## Status

Research pending.

## Results and submissions

## Reproduction
""", encoding="utf-8")
    (folder / "RESEARCH.md").write_text(f"""# Erdős {number} · Research log

[Back to overview](README.md)

## References

## Approaches and experiments

## Review and objections

## Obstacle and next step
""", encoding="utf-8")
    label = title.replace("|", r"\|").replace("[", r"\[").replace("]", r"\]")
    row = f"| [{number} · {label}]({path}/README.md) | [Log]({path}/RESEARCH.md) |"
    index.write_text(header + separator + rows + "\n" + row + gap + footer, encoding="utf-8")
    print(f"Created {path}/README.md")


if __name__ == "__main__":
    main()
