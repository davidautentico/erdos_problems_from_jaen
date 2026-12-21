# Problemas de Erdős desde Jaén

Cada problema tiene su propio enunciado, diario de investigación, demostraciones y experimentos. El número de carpeta coincide con el del [catálogo de Erdős](https://www.erdosproblems.com/).

## Índice

| Problema | Investigación |
| --- | --- |
| [307 · Productos de sumas de recíprocos de primos](problems/307/README.md) | [Diario](problems/307/RESEARCH.md) |
| [302 · Sumas de dos fracciones unitarias](problems/302/README.md) | [Diario](problems/302/RESEARCH.md) |
| [142 · Conjuntos sin progresiones aritméticas](problems/142/README.md) | [Diario](problems/142/RESEARCH.md) |

## Retomar una investigación

Abre la ficha del problema y consulta la última entrada de su `RESEARCH.md`. Los diarios registran las referencias, los intentos fallidos, las objeciones de revisión y el siguiente paso. Para el trabajo previo sobre el 307, continúa desde [su diario](problems/307/RESEARCH.md).

## Añadir un problema

Desde la raíz, sustituye el número y el título de este ejemplo por los del problema elegido.

```sh
python3 new_problem.py 123 "Título breve"
```

El comando añade una fila al índice y crea esta estructura sin sobrescribir problemas existentes.

```text
problems/123/
├── README.md      Ficha, estado y enlaces a los resultados
├── RESEARCH.md    Diario cronológico
├── proofs/        Demostraciones y notas matemáticas
└── code/          Experimentos y comprobaciones reproducibles
```

Mantén el estado en la ficha de cada problema. Para citar un resultado enviado a revisión, enlaza la versión correspondiente de Git.
