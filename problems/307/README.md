# Erdős 307 · Productos de sumas de recíprocos de primos

[Índice general](../../README.md) · [Enunciado original](https://www.erdosproblems.com/307) · [Diario de investigación](RESEARCH.md)

¿Existen dos conjuntos finitos de primos $P$ y $Q$ tales que

$$
\left(\sum_{p\in P}\frac{1}{p}\right)
\left(\sum_{q\in Q}\frac{1}{q}\right)=1\,?
$$

**Estado en el proyecto.** Abierto, con ocho resultados parciales enviados a revisión. El último trabajo caracteriza el defecto cero mediante congruencias. Queda por demostrar que necesariamente falla alguna de ellas. El [diario](RESEARCH.md#retiradas-simultáneas) detalla el bloqueo y el siguiente paso.

## Resultados y envíos

| Trabajo | Código | Envío |
| --- | --- | --- |
| [Cota del producto para 61 primos](proofs/product.md) | [Criba](code/sieve.cpp) y [recuento](code/check.py) | `rz8zvs` |
| [Convergencia y condiciones de cuadrado](proofs/cycles.md) | [Comprobaciones](code/test_cycles.py) | `g7c9bc` |
| [Descenso del determinante y recuento](proofs/descent.md) | [Comprobaciones](code/test_descent.py) | `rr378k` |
| [Unicidad de la eliminación de un primo](proofs/support.md) | [Comprobaciones](code/test_support.py) | `ekmhug` |
| [Límites de las pruebas locales](proofs/roots.md) | [Comprobaciones](code/test_roots.py) | `v8srqs` |
| [Defecto entero](proofs/defect.md) | [Comprobaciones](code/test_defect.py) | `dad5kd` |
| [Cota uniforme por base](proofs/uniform.md) | [Comprobaciones](code/test_uniform.py) | `h7wafj` |
| [Retiradas simultáneas](proofs/simultaneous.md) | [Comprobaciones](code/test_simultaneous.py) | `rp9vs2` |

## Reproducción

Desde la raíz del repositorio, ejecuta las siete comprobaciones con Python 3.9 o posterior. Solo usan la biblioteca estándar.

```sh
cd problems/307/code
for test in test_*.py; do python3 "$test" || exit 1; done
```

En ese mismo directorio, reproduce por separado el cálculo intensivo del primer trabajo con un compilador C++17 y Python. Mantén activas las aserciones.

```sh
clang++ -O3 -std=c++17 sieve.cpp -o sieve
./sieve
python3 check.py
```

Ambos programas deben contar 7 496 707 398 conjuntos y la criba debe dejar cero candidatos. Las demás comprobaciones ilustran pasos concretos de las pruebas.
