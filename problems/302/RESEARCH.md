# Erdős 302 · Diario de investigación

[Volver a la ficha](README.md)

## 21 de diciembre de 2026 · Selección

Consulté [Erdős Problem a Day](https://erdosproblemaday.com/) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems). Descarté 1038, 1039 y 1061 por antecedentes de solución. Elegí el [302](https://www.erdosproblems.com/302) por su parametrización elemental y porque se pueden comprobar exactamente instancias finitas. No existe una clasificación objetiva de dificultad. La [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/302.lean) pide el valor de la densidad. La conjetura de 1/2 ya fue refutada por Cambie.

## Intentos y antecedentes

* El empaquetado voraz de ternas disjuntas con N = 200000 deja cotas superiores por encima de 0,88. No alcanza la [cota anunciada de 0,830783022367](https://github.com/google-deepmind/formal-conjectures/issues/8352). Los ensayos son finitos.
* Consideré añadir pares con pocos factores primos pequeños a la construcción de Cambie. [Khanukov](https://github.com/khanukov/erdos302) ya obtuvo una mejora lineal usando el trabajo de Della Pietra. Abandoné esta vía porque tampoco identifica el óptimo.
* La convergencia y una fórmula variacional con error de truncación de orden (log R)^(-1/1000) ya figuran en el [manuscrito de Khanukov](https://github.com/khanukov/erdos302/tree/ec770bcfd86861bac7f682c5f839d094cc16c604/paper/limit-density). [Çıracıoğlu](https://github.com/erenciracioglu-dotcom/erdos-302-limit-exists) formaliza la existencia y separa escalas. El manuscrito deja sin extraer las constantes y su estimación finita contiene un factor exponencial en el número de primos.

## Siguiente paso

Obtener un módulo numérico directo en N. Sumar los factores de la dilatación y los de las formas lineales en escalas separadas. Sustituir la inclusión-exclusión completa del recuento de coprimos por truncación de Bonferroni.

## Resultado candidato y comprobaciones

La [nota](proofs/rate.md) separa las escalas de v y d. Al sumar sobre k = n − 2j, el exponente B menor que 1 permite incluir las dilataciones pequeñas sin una estimación separada del problema de la tabla de multiplicar. El exponente de truncación obtenido es 0,0069. Una segunda aplicación de Bonferroni evita el error de contar todos los divisores del primorial. La estimación directa tiene exponente 1/150 en el logaritmo de N.

[check.py](code/check.py) certificó con fracciones que B+C supera 1,0092 y que el exponente de los vértices excepcionales supera 0,00692. Para N de 1 a 48 coincidieron las ternas directas y las parametrizadas, y también los máximos truncados y su descomposición para R en {2,4,8}. Para N hasta 24 se comprobó la codificación por inclusión y exclusión. Ejemplos finitos obtenidos son f(24) = 21 y f(48) = 41.

## Bloqueo para la pregunta completa

La serie final tiene un módulo explícito, pero sus sumandos codifican los mismos problemas finitos y no identifican una estructura extremal. Incluso para conseguir un error inferior a 1 con el teorema se requiere que el logaritmo en base 2 de N, redondeado hacia arriba, supere exp(45000). El siguiente paso es estudiar las componentes conexas dentro de cada bloque de números lisos y acotar el peso de los vértices de componentes grandes. Así se podría reemplazar la enumeración global por optimizaciones pequeñas con error medible.

## Revisión adversarial

Un subagente de GPT-6 recibió la nota sin el razonamiento previo y emitió un dictamen favorable sin objeciones. Revisó los dos márgenes numéricos estrechos, el redondeo en la segunda criba y el corolario de inclusión y exclusión. Esta revisión automática no certifica la prioridad del resultado ni sustituye la evaluación humana. Se clasifica como avance parcial.

## Envío del 21 de diciembre de 2026

[Versión enviada](https://github.com/davidautentico/erdos_problems_from_jaen/tree/62106023dcc5ca945e94cbb9741843f60dbaaa8c/problems/302). Erdős Problem a Day confirmó la recepción con identificador `kh2gmh`. Categoría `partial`, firmado como David Rosa, con uso de IA declarado. Queda en cola de evaluación.
