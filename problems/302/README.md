# Erdős 302 · Sumas de dos fracciones unitarias

[Índice general](../../README.md) · [Enunciado original](https://www.erdosproblems.com/302) · [Diario de investigación](RESEARCH.md)

## Enunciado

Estimar el tamaño máximo $f(N)$ de un subconjunto de $\{1,\ldots,N\}$ sin tres elementos distintos $a,b,c$ tales que
$$
 1/a=1/b+1/c.
$$
En particular, ¿es $f(N)=(1/2+o(1))N$? Cambie ya refutó esa posibilidad con los impares hasta $N/4$ y los enteros mayores que $N/2$. La [versión formal](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/302.lean) pide determinar el valor límite.

## Estado y resultados

**Resultado parcial.** La [nota en inglés](proofs/rate.md) propone para $N\ge2$ la estimación
$$
 \left|\frac{f(N)}N-\alpha\right|\le e^{300}\lceil\log_2 N\rceil^{-1/150}.
$$
La existencia de $\alpha$ ya se conocía. La nota incluye una serie racional con error prescrito. Incluso el primer término requiere enumerar familias de un tamaño inabordable. La estimación no estrecha el intervalo numérico conocido de la densidad óptima.

## Reproducción

Desde la raíz, con Python 3.9 o posterior y sin dependencias externas

```sh
python3 problems/302/code/check.py
python3 problems/302/code/greedy.py
```

El primer programa acota logaritmos con aritmética racional y contrasta dos formas de contar para $1\le N\le48$. El segundo ensaya empaquetados voraces y muestra el corte, el sentido de recorrido y la cota finita. La demostración asintótica es analítica.

## Componentes conexas

La [segunda nota](proofs/components.md) obtiene una serie de términos no negativos para el déficit de densidad, una cota inferior para el error de truncación y una prueba de que las componentes de tamaño acotado tienen masa asintótica nula al crecer el corte. El valor óptimo sigue abierto.

```sh
python3 problems/302/code/components.py
python3 problems/302/code/weights.py
```

El primer programa calcula tamaños de componentes y verifica un empaquetado de ternas. El segundo enumera patrones y calcula pesos racionales. Las columnas indican el corte, el tamaño máximo, la masa incluida y la pérdida de densidad aportada al aumentar el corte en una unidad.
