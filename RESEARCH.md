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
