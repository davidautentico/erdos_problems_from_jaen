"""Crea una carpeta por problema y registra sus enlaces en el índice."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numero", type=int)
    parser.add_argument("titulo")
    args = parser.parse_args()
    number = args.numero
    title = " ".join(args.titulo.split())
    if number < 1 or not title:
        parser.error("Indica un número positivo y un título no vacío.")

    root = Path(__file__).resolve().parent
    index = root / "README.md"
    folder = root / "problems" / str(number)
    path = folder.relative_to(root).as_posix()
    content = index.read_text(encoding="utf-8")
    if folder.exists() or f"({path}/README.md)" in content:
        parser.error(f"El problema {number} ya existe.")
    header, separator, rest = content.partition("| --- | --- |\n")
    rows, gap, footer = rest.partition("\n\n")
    if not separator or not gap:
        parser.error("No se encontró la tabla del índice en README.md.")

    folder.mkdir(parents=True)
    for name in ("proofs", "code"):
        (folder / name).mkdir()
        (folder / name / ".gitkeep").touch()
    (folder / "README.md").write_text(f"""# Erdős {number} · {title}

[Índice general](../../README.md) · [Enunciado original](https://www.erdosproblems.com/{number}) · [Diario de investigación](RESEARCH.md)

## Enunciado

Pendiente de verificar.

## Estado

Investigación sin iniciar.

## Resultados y envíos

## Reproducción
""", encoding="utf-8")
    (folder / "RESEARCH.md").write_text(f"""# Erdős {number} · Diario de investigación

[Volver a la ficha](README.md)

## Referencias

## Intentos y experimentos

## Revisión y objeciones

## Bloqueo y siguiente paso
""", encoding="utf-8")
    label = title.replace("|", r"\|").replace("[", r"\[").replace("]", r"\]")
    row = f"| [{number} · {label}]({path}/README.md) | [Diario]({path}/RESEARCH.md) |"
    index.write_text(header + separator + rows + "\n" + row + gap + footer, encoding="utf-8")
    print(f"Creado {path}/README.md")


if __name__ == "__main__":
    main()
