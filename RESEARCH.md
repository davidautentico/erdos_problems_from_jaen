# Estado de la investigación · 21 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/) y la [base comunitaria](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) incluyen el [307](https://www.erdosproblems.com/307) como verificable. Elegí la pregunta de Barbeau sobre dos conjuntos finitos de primos cuyas sumas de recíprocos tengan producto uno. El 848 se descartó por el resultado asintótico de Sawhney y la dificultad distinta de los casos pequeños.

[Bonfioli, versión 1.78.4](https://github.com/ElVec1o/erdos307), [archivo](https://doi.org/10.5281/zenodo.20684626), excluye tamaños hasta 60 y trata parte del nivel 61. La exclusión de 60 depende de cálculo parcialmente formalizado. No encontré la cota de README.md en las fuentes consultadas. No se garantiza prioridad.

## Vías y límites

La desigualdad S(U) ≥ 2 por sí sola no acota el primo máximo en el nivel 61, pues los primeros 60 ya superan 2. Tampoco basta ensayar particiones de un conjunto fijo. En cambio, acotar el producto permite recorrer todos los soportes del intervalo y descartar todas sus particiones con una sola máscara de caracteres cuadráticos. Véanse la demostración y los comandos en README.md.

A escala 10^12 la criba visitó 7 496 707 399 nodos, uno más que el recuento exacto. El redondeo hacia arriba admite pruebas adicionales. Se aumentó la escala a 10^14 para comprobarlo. La suma decimal de Python es solo informativa. Las comparaciones finales son racionales exactas.

## Siguiente paso

Sigue abierta la existencia. Para salir del intervalo finito, fijar los 59 primos menores de un soporte de tamaño 61 y usar que, para cada primo retenido, el producto de los dos restantes debe tener un carácter prescrito. Combinar con la condición de cuadrado entero para N(S(U) ± 2). El obstáculo es controlar simultáneamente los dos últimos primos cuando la suma de los primeros 59 supera 2. No se deduce una exclusión global de la escasez experimental de supervivientes.

## Comprobación final

A escala 10^14 se visitaron 7 496 707 398 soportes, exactamente el total de Python, sin supervivientes. Como la cobertura está demostrada, la igualdad de recuentos descarta pruebas sobrantes en esta ejecución. La revisión adversarial de otro agente GPT-6 examinó la aritmética, la cobertura, las máscaras y la dependencia externa.

## Segunda investigación · 21 de diciembre de 2026

[Pruebas](cycles.md) y [comprobaciones](test_cycles.py). Resultado parcial independiente del cómputo de 61 primos. Se revisó el [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) en particular thm:a9, cor:a9rate y los sectores de dos primos. No encontré una solución completa ni estas dos conclusiones en las fuentes consultadas.

* Al retirar un primo p de A y otro q de B quedan a,b. Con D la derivada aritmética, las ecuaciones lineales dan Δ=ab−D(a)D(b)>0, p=(b²+aD(b))/Δ y q=(a²+bD(a))/Δ. Esto elimina las dos incógnitas para una partición fija. No impide que Δ sea pequeño ni controla todos los núcleos posibles. Los caracteres del producto no eliminan la necesidad de determinar la partición.
* Cambio de estrategia. La separación entre racionales obliga a que aparezca un primo intermedio salvo en un conjunto excepcional cuantificado. La congruencia del compañero módulo q² permite demostrar la convergencia de la serie de recíprocos de los miembros de todas las soluciones. La unicidad del compañero es esencial.
* Vía independiente. La condición D(m)±2m cuadrado se vuelve lineal en un factor primo grande. El segundo momento da un resultado sin hipótesis de ausencia de cuadrados en m. En el signo menos la anulación del coeficiente produce las familias r^(2r)p. Son ajenas a las soluciones por contener cuadrados.
* Experimento reproducible con python3 test_cycles.py hasta 200 000. Se verificaron los núcleos 16 y 729, 1550 miembros de las familias, 222 cuadrados adicionales del signo menos, 253 del signo más y 1861 clases locales no vacías. Los ensayos locales no presuponen soluciones. Ningún recuento finito interviene en las pruebas.
* Revisión adversarial por agente independiente GPT-6 superada. Se precisaron el conjunto contado, la base del logaritmo y el dominio del umbral H.

### Bloqueo y próximo paso

La convergencia permite incluso infinitos miembros muy separados. El conteo por clases deja el término 1 por cada núcleo cuando el intervalo es más corto que el módulo. Además el argumento de separación admite excepciones con partes pequeñas grandes. Para abordar la existencia hay que excluir también candidatos aislados. Investigar si las divisibilidades simultáneas de ambos numeradores por Δ, junto con que los cocientes sean primos mayores que los factores respectivos de a,b, imponen un descenso a un núcleo menor. No hay tal descenso demostrado.

## Tercera investigación · Descenso y extensiones

[Demostración](descent.md) y [pruebas locales](test_descent.py). El [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) ya contiene las fórmulas del paso anterior (thm:frame), la factorización (prop:divisor) y el cierre con un primo (prop:oneprime). La búsqueda bibliográfica no localizó una resolución completa. La idea de contar usando divisores en un intervalo tiene antecedentes en el estudio de [números de Giuga](https://math.dartmouth.edu/~carlp/giugafinal.pdf).

Al escribir A=ap y c=D(a), el determinante G(b)=ab−cD(b) en divisores b de B pasa de a a a². Retirar un primo no conserva el cierre. La positividad no implica monotonía, como demuestra el ejemplo de descent.md. Tampoco basta contar las factorizaciones al quitar dos primos, porque para cada a podrían quedar demasiados b. Se descartó una primera estimación con exponente 2/5 por este motivo.

En cambio, para cada divisor d de B se obtiene una clase única de p módulo d² si existe una extensión. Dos extensiones del mismo a satisfacen mcd(B₁,B₂)² | p₁−p₂. Aplicando la congruencia en ambas orientaciones con intervalos asimétricos se demuestra que para k fijo hay O_k(X^(1−1/(4k)) (1+log X)^2) pares hasta X con un lado de a lo sumo k primos. También mejora el resultado sin restricción de cardinalidad. Revisión adversarial independiente superada. El experimento local dio 257 clases únicas y 331 casos incompatibles en 588 ensayos con divisores compuestos. No son soluciones de la ecuación completa.

### Bloqueo y próximo paso

La obstrucción persiste incluso si queda un único p en cada clase. Para un candidato aislado las congruencias para varios divisores de B son compatibles por construcción. El siguiente paso es estudiar qué se puede demostrar usando simultáneamente G(B)=a² y G(b)>0 en todos los divisores, en particular si la sucesión de valores sobre los prefijos de primos ordenados admite un descenso que conserve el cierre. El contraejemplo sin cierre no zanja esta cuestión.

### Actualización sobre la monotonía

Resuelto el subproblema de monotonía planteado arriba. Si p,q son los primos mínimos de A,B, orientar para que p(B/A)² ≤ q, lo que siempre es posible por simetría. Entonces G(br)/G(b)>r²/(q+r)≥r/2 en cada arista del retículo de divisores de B. El descenso termina exactamente en G(1)=a. No conserva la igualdad de las sumas. Persiste el bloqueo de producir un ciclo menor. Como siguiente paso, investigar si se pueden reemplazar varios factores retirados por bloques de menor producto con cambios de signo opuesto en las sumas, recuperando el cierre. La unicidad de la regla de Bonfioli excluye sustituir solo un primo por lado manteniendo los dos núcleos.
