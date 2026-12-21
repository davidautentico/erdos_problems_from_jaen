# Erdős 142 · Conjuntos sin progresiones aritméticas

[Índice](../../README.md) · [Enunciado](https://www.erdosproblems.com/142) · [Diario](RESEARCH.md)

Para cada entero fijo $k\ge 3$, sea $r_k(N)$ el máximo cardinal de un subconjunto de $\{1,\ldots,N\}$ sin progresiones aritméticas no constantes de longitud $k$. Se pide una fórmula asintótica, es decir, hallar $f_k$ tal que $r_k(N)/f_k(N)\to1$ cuando $N\to\infty$.

**Abierto.** La [prueba parcial](proofs/diagonal.md) acota el primer $N$ para el que $r_k(N)\le N-k$. Si $k\ge9$ es compuesto, $p$ es el primo anterior, $s=\lfloor\sqrt k\rfloor$ y $(3s+1)(k-p)\le k$, basta tomar $N=(k-1)p+3s(k-p)$. La comparación bibliográfica y el alcance se detallan en el diario.

Desde la raíz, ejecuta `python3 problems/142/code/check.py` con Python 3.9 o posterior. El programa calcula tres umbrales pequeños y comprueba la aritmética de las cotas.
