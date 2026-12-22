# Erdős 307 · Diario del 21 de diciembre de 2026

[Índice del problema](README.md) · [Última investigación](#retiradas-simultáneas)

Las entradas siguen el orden cronológico. Ejecuta los comandos de este diario desde [code/](code/).

El [tablero](https://erdosproblemaday.com/) y la [base comunitaria](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) incluyen el [307](https://www.erdosproblems.com/307) como verificable. Elegí la pregunta de Barbeau sobre dos conjuntos finitos de primos cuyas sumas de recíprocos tengan producto uno. El 848 se descartó por el resultado asintótico de Sawhney y la dificultad distinta de los casos pequeños.

[Bonfioli, versión 1.78.4](https://github.com/ElVec1o/erdos307), [archivo](https://doi.org/10.5281/zenodo.20684626), excluye tamaños hasta 60 y trata parte del nivel 61. La exclusión de 60 depende de cálculo parcialmente formalizado. No encontré la cota de [product.md](proofs/product.md) en las fuentes consultadas. No se garantiza prioridad.

## Vías y límites

La desigualdad S(U) ≥ 2 por sí sola no acota el primo máximo en el nivel 61, pues los primeros 60 ya superan 2. Tampoco basta ensayar particiones de un conjunto fijo. En cambio, acotar el producto permite recorrer todos los soportes del intervalo y descartar todas sus particiones con una sola máscara de caracteres cuadráticos. Véanse la demostración y los comandos en [product.md](proofs/product.md).

A escala 10^12 la criba visitó 7 496 707 399 nodos, uno más que el recuento exacto. El redondeo hacia arriba admite pruebas adicionales. Se aumentó la escala a 10^14 para comprobarlo. La suma decimal de Python es solo informativa. Las comparaciones finales son racionales exactas.

## Siguiente paso

Sigue abierta la existencia. Para salir del intervalo finito, fijar los 59 primos menores de un soporte de tamaño 61 y usar que, para cada primo retenido, el producto de los dos restantes debe tener un carácter prescrito. Combinar con la condición de cuadrado entero para N(S(U) ± 2). El obstáculo es controlar simultáneamente los dos últimos primos cuando la suma de los primeros 59 supera 2. No se deduce una exclusión global de la escasez experimental de supervivientes.

## Comprobación final

A escala 10^14 se visitaron 7 496 707 398 soportes, exactamente el total de Python, sin supervivientes. Como la cobertura está demostrada, la igualdad de recuentos descarta pruebas sobrantes en esta ejecución. La revisión adversarial de otro agente GPT-6 examinó la aritmética, la cobertura, las máscaras y la dependencia externa.

## Segunda investigación · 21 de diciembre de 2026

[Pruebas](proofs/cycles.md) y [comprobaciones](code/test_cycles.py). Resultado parcial independiente del cómputo de 61 primos. Se revisó el [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) en particular thm:a9, cor:a9rate y los sectores de dos primos. No encontré una solución completa ni estas dos conclusiones en las fuentes consultadas.

* Al retirar un primo p de A y otro q de B quedan a,b. Con D la derivada aritmética, las ecuaciones lineales dan Δ=ab−D(a)D(b)>0, p=(b²+aD(b))/Δ y q=(a²+bD(a))/Δ. Esto elimina las dos incógnitas para una partición fija. No impide que Δ sea pequeño ni controla todos los núcleos posibles. Los caracteres del producto no eliminan la necesidad de determinar la partición.
* Cambio de estrategia. La separación entre racionales obliga a que aparezca un primo intermedio salvo en un conjunto excepcional cuantificado. La congruencia del compañero módulo q² permite demostrar la convergencia de la serie de recíprocos de los miembros de todas las soluciones. La unicidad del compañero es esencial.
* Vía independiente. La condición D(m)±2m cuadrado se vuelve lineal en un factor primo grande. El segundo momento da un resultado sin hipótesis de ausencia de cuadrados en m. En el signo menos la anulación del coeficiente produce las familias r^(2r)p. Son ajenas a las soluciones por contener cuadrados.
* Experimento reproducible con python3 test_cycles.py hasta 200 000. Se verificaron los núcleos 16 y 729, 1550 miembros de las familias, 222 cuadrados adicionales del signo menos, 253 del signo más y 1861 clases locales no vacías. Los ensayos locales no presuponen soluciones. Ningún recuento finito interviene en las pruebas.
* Revisión adversarial por agente independiente GPT-6 superada. Se precisaron el conjunto contado, la base del logaritmo y el dominio del umbral H.

### Bloqueo y próximo paso

La convergencia permite incluso infinitos miembros muy separados. El conteo por clases deja el término 1 por cada núcleo cuando el intervalo es más corto que el módulo. Además el argumento de separación admite excepciones con partes pequeñas grandes. Para abordar la existencia hay que excluir también candidatos aislados. Investigar si las divisibilidades simultáneas de ambos numeradores por Δ, junto con que los cocientes sean primos mayores que los factores respectivos de a,b, imponen un descenso a un núcleo menor. No hay tal descenso demostrado.

## Tercera investigación · Descenso y extensiones

[Demostración](proofs/descent.md) y [pruebas locales](code/test_descent.py). El [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) ya contiene las fórmulas del paso anterior (thm:frame), la factorización (prop:divisor) y el cierre con un primo (prop:oneprime). La búsqueda bibliográfica no localizó una resolución completa. La idea de contar usando divisores en un intervalo tiene antecedentes en el estudio de [números de Giuga](https://math.dartmouth.edu/~carlp/giugafinal.pdf).

Al escribir A=ap y c=D(a), el determinante G(b)=ab−cD(b) en divisores b de B pasa de a a a². Retirar un primo no conserva el cierre. La positividad no implica monotonía, como demuestra el ejemplo de descent.md. Tampoco basta contar las factorizaciones al quitar dos primos, porque para cada a podrían quedar demasiados b. Se descartó una primera estimación con exponente 2/5 por este motivo.

En cambio, para cada divisor d de B se obtiene una clase única de p módulo d² si existe una extensión. Dos extensiones del mismo a satisfacen mcd(B₁,B₂)² | p₁−p₂. Aplicando la congruencia en ambas orientaciones con intervalos asimétricos se demuestra que para k fijo hay O_k(X^(1−1/(4k)) (1+log X)^2) pares hasta X con un lado de a lo sumo k primos. También mejora el resultado sin restricción de cardinalidad. Revisión adversarial independiente superada. El experimento local dio 257 clases únicas y 331 casos incompatibles en 588 ensayos con divisores compuestos. No son soluciones de la ecuación completa.

### Bloqueo y próximo paso

La obstrucción persiste incluso si queda un único p en cada clase. Para un candidato aislado las congruencias para varios divisores de B son compatibles por construcción. El siguiente paso es estudiar qué se puede demostrar usando simultáneamente G(B)=a² y G(b)>0 en todos los divisores, en particular si la sucesión de valores sobre los prefijos de primos ordenados admite un descenso que conserve el cierre. El contraejemplo sin cierre no zanja esta cuestión.

### Actualización sobre la monotonía

Resuelto el subproblema de monotonía planteado arriba. Si p,q son los primos mínimos de A,B, orientar para que p(B/A)² ≤ q, lo que siempre es posible por simetría. Entonces G(br)/G(b)>r²/(q+r)≥r/2 en cada arista del retículo de divisores de B. El descenso termina exactamente en G(1)=a. No conserva la igualdad de las sumas. Persiste el bloqueo de producir un ciclo menor. Como siguiente paso, investigar si se pueden reemplazar varios factores retirados por bloques de menor producto con cambios de signo opuesto en las sumas, recuperando el cierre. La unicidad de la regla de Bonfioli excluye sustituir solo un primo por lado manteniendo los dos núcleos.

## Cuarta investigación · Eliminaciones con repartición completa

[Prueba](proofs/support.md) y [ensayos](code/test_support.py). Se revisaron el [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) y la [gran criba cuadrática de Heath-Brown, reproducida en (10)](https://arxiv.org/pdf/2505.09637#page=3). No se localizó una solución completa. Se permiten cambios de lado de cualquier número de primos tras eliminar uno.

* La condición de los dos cuadrados por sí sola obliga a que haya como máximo una eliminación admisible. El grafo de soportes es un bosque. El orden de adición se recupera mediante símbolos de Legendre y la gran criba acota la cantidad de primos pequeños a lo largo de cada camino. La suma de recíprocos de los primos añadidos converge uniformemente en el sentido de la cota de cola de support.md.
* El intento de excluir dos pasos consecutivos mediante los factores BC−AF y AC−BF falló. Si F es par, C+F y C−F coinciden módulo 4. Sí se deduce que todo vértice interno es múltiplo de 6 y que añadir 2 produce una componente de dos vértices.
* Los bloques eliminables compuestos exclusivamente por un número impar de primos impares se intersecan dos a dos. La prueba usa reciprocidad cuadrática. No cubre sustituciones con primos ajenos al soporte.
* python3 test_support.py probó 3472 soportes pares de dos a seis primos entre los primeros quince. En 254 quedó exactamente un candidato local, en los demás ninguno. También se comprobaron 15015 identidades algebraicas. El resultado matemático no depende de la enumeración.

### Bloqueo y próximo paso

La unicidad de la eliminación no implica su existencia. En particular una raíz del bosque puede satisfacer ambas condiciones de cuadrado sin que se haya demostrado que cumple las dos ecuaciones originales. Estudiar si las ecuaciones individuales D(A)=B y D(B)=A excluyen una raíz sin predecesores. Para cada primo p de AB, la condición local exige que p sea residuo cuadrático en todos los demás primos impares. Si ninguno pasa, hay que explicar por qué esa configuración es imposible o cambiar a sustituciones que introduzcan factores nuevos. La restricción de intersección permite priorizar bloques impares, pero no garantiza el cierre.

La revisión adversarial de otro agente GPT-6 cubrió el argumento principal y ambas extensiones sin objeciones abiertas.

## Quinta investigación · ¿Qué fuerza la primera eliminación?

[Prueba](proofs/roots.md) y [ensayos locales](code/test_roots.py). Se contrastaron el [problema original](https://www.erdosproblems.com/307), la proposición nolocal del [artículo de Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) y la [desigualdad de Heath-Brown, ecuación (10)](https://arxiv.org/pdf/2505.09637#page=3). No se identificó una solución completa ni se garantiza prioridad.

Se intentó forzar un divisor propio admisible con las congruencias individuales, la masa y los caracteres cuadráticos. La construcción de roots.md refuta esa implicación para una relajación precisa. Para cualesquiera m, k y tolerancia positiva se obtienen soportes sin descenso por eliminación de ningún bloque, con las dos igualdades aproximadas en error relativo y exactas módulo mR^k, donde R contiene todos los primos salvo 26. Pasan todas las pruebas de cofactor cuadrático en los primos del soporte. Ninguna partición resuelve la ecuación. No son contraejemplos al problema de existencia.

La primera idea de añadir un primo para ajustar la masa ya superior a dos permitía volver a quitarlo. Se sustituyeron los últimos términos por un grupo de masa controlada que fuerza la presencia de toda la base. Los 26 primos adicionales se fuerzan individualmente mediante signos en 26 primos de la base. Se reservaron dos elecciones finales para ajustar el cociente real y excluir particiones exactas mediante la gran criba.

Con python3 test_roots.py pasaron 168 realizaciones locales módulo potencias de primos y las pruebas de sumas de cinco pares para todos los primos 1 módulo 4 entre 29 y 499. El programa no genera los enormes soportes del argumento asintótico. La prueba es independiente de los ensayos.

### Bloqueo y próximo paso

El resultado no impone las congruencias individuales en los últimos 26 primos. Tampoco asegura que D(N)±2N sean cuadrados enteros. Para un cierre real hay que usar información que falta en esta relajación. Estudiar el defecto entero t=(D(A)−B)/A cuando se cumplen las pruebas de cuadrados con N=AB y D(N)=A²+B². Entonces t=(A−D(B))/B por coprimalidad. Analizar si t=0 se puede excluir en las raíces usando simultáneamente las dos factorizaciones de D(N)±2N. Hasta ahora no hay una prueba de existencia del primer descenso.

Revisión adversarial independiente por otro agente GPT-6 superada, incluida la exclusión de todas las particiones en la última versión.

## Sexta investigación · El defecto entero

[Pruebas](proofs/defect.md) y [ensayos](code/test_defect.py). La identidad t=(D(A)−B)/A=(A−D(B))/B en el conjunto definido por D(AB)=A²+B² ya es la proposición pairform de [Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex). Véanse también prop:ladder y los ejemplos numéricos posteriores a prop:window. No encontré una solución completa. Se usaron Bombieri–Vinogradov y la [criba lineal de Jurkat–Richert, pp. 5–6](https://www.math.columbia.edu/~avizeff/additive/talk_18.pdf).

* Se intentó separar el cero por un margen de error cuando el primer cociente es cero. No hay tal margen, incluso exigiendo que el denominador reducido del segundo tenga como máximo tres factores primos. La construcción impone D(A)=B y da aproximaciones estrictas D(B)/A→1 por ambos lados sin que ningún subconjunto admita solución. No son ejemplos de t entero compartido.
* Exigir directamente la primalidad simultánea de p y (a+cp)/b no estaba justificado. Una criba ponderada permite tres factores y controla los cuadrados. La base está elegida para que su masa exceda dos por menos que cualquier término. Su paridad excluye las reparticiones exactas y la finitud de sus particiones conserva esa exclusión ante colas de masa suficientemente pequeña.
* Para la igualdad exacta de ambos cocientes se generalizó el argumento de dos intervalos a todos los signos de c=D(a)−ta. Los dos cocientes de productos dan la cota inferior necesaria cuando se pierde la positividad de c. La suma de 1/√N converge incluso sobre todos los soportes con las dos condiciones de cuadrado.
* python3 test_defect.py comprueba cinco bases pequeñas, la congruencia, la cancelación del denominador y las desigualdades de la criba. Se corrigieron bases de prueba iniciales que no cumplían la coprimalidad. No es una generación numérica de las familias asintóticas.
* La revisión adversarial independiente pidió explicitar el producto auxiliar Q y la normalización del término principal en la criba. Se incorporaron y la segunda revisión, incluida la sección 4, terminó sin objeciones abiertas.

### Bloqueo y próximo paso

Si D(A)=B, la igualdad D(AB)=A²+B² ya equivale exactamente a D(B)=A. Las aproximaciones construidas quedan fuera de ese conjunto. Sobre él la estimación de la sección 4 no distingue t=0 de los enteros vecinos. Queda por excluir una solución aislada. Para comparar los dos regímenes, estudiar la ecuación exacta c b D(u)=(ab−cD(b))u−a² obtenida al escribir A=ap, c=D(a), B=bu=a+cp. Para una base fija con ab−cD(b)>0 exige una masa s(u) acotada inferiormente cuando u crece. La criba fuerza precisamente lo contrario. Buscar control uniforme cuando la base también varía, sin suponer que la cola de una solución sea casi prima.

## Séptima investigación · Control uniforme de la ecuación exacta

[Prueba](proofs/uniform.md) y [ensayos](code/test_uniform.py). Se consultó el [preprint de Ye y Tao del 20 de diciembre](https://zenodo.org/records/25437792) y su [fuente etiquetada](https://github.com/yeezy888/erdos307-lean/blob/v1.0.0/paper/Ye_Tao_Erdos307_EN.tex). El artículo declara abierto el problema. Su estimación global O_ε(X^(8/9+ε)) mejora las estimaciones globales anteriores de este proyecto. Su extensión a sistemas desplazados también es relevante para defect.md. Su teorema sobre la primera derivada exacta deja hasta dos primos excepcionales con ahorro de potencia, frente a los tres de nuestra construcción, que además excluye todos los subconjuntos. No se reivindica prioridad en esas comparaciones.

La ecuación cb D(u)=(ab−cD(b))u−a² implica una clase fija módulo M=cb y otra módulo d² por cada d|u. Se intentó controlar los saltos de divisores solo por la masa. Eso deja un término dependiente de a². Inspirándose en la sección sobre rectas trasladadas de Ye y Tao y las ventanas de divisores de Phillips, se combinó la clase módulo M con la identidad bu=a+cp. Si p es pequeño, queda controlado por la masa de bu y una clase módulo b². Si es grande, se controla a/M. Esto elimina la dependencia de los coeficientes en el conteo local.

Para cada base, incluso permitiendo c positivo distinto de D(a) con mcd(a,cb)=1, hay a lo sumo 27√(HJ) colas libres de cuadrados en cualquier intervalo de longitud H≥1 con a lo sumo J primos. La constante es independiente de la posición del intervalo y de toda la base. Se deduce una cota para u≤U sin suponer que la cola sea casi prima. Dos revisiones adversariales por un segundo agente GPT-6, antes y después de generalizar, concluyeron sin objeciones. El ensayo python3 test_uniform.py verificó los cálculos para bases pequeñas y bu≤100000, incluyendo los valores 1,2,6,42,1806,47058 cuando a=b=c=1. Este último caso no satisface c=D(a).

### Bloqueo y próximo paso

La estimación es uniforme por base. No se puede sumar sin más sobre todas las bases ni deducir inexistencia del límite superior. En particular una clase compatible puede contener un único candidato. Para un ciclo, cada p|A da una base a=A/p diferente con la misma B. Estudiar la compatibilidad simultánea de estas representaciones usando c=D(a) y no solo mcd(a,c)=1. Comprobar primero qué congruencias son ya consecuencias automáticas de D(A)=B. El objetivo pendiente sigue siendo descartar t=0.

## Retiradas simultáneas

[Pruebas](proofs/simultaneous.md) y [ensayo](code/test_simultaneous.py). Se contrastaron la forma de pares de [Bonfioli](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) y la ecuación twotest de [Ye y Tao](https://github.com/yeezy888/erdos307-lean/blob/v1.0.0/paper/Ye_Tao_Erdos307_EN.tex). Estos últimos combinan dos módulos de eliminación mediante su mcd para otro problema de terminación. No se encontró una refutación completa ni se asegura prioridad.

Si D(A)=B, al retirar p de A y escribir B=bu, el error de la ecuación de la séptima investigación es exactamente D(A/p)·(D(B)−A). Las igualdades no son independientes. En cambio, sin suponer el ciclo, el módulo c_p=D(A/p) divide D(A)D(B)−AB exactamente cuando D(B)≡pB mod c_p. Dos módulos comparten como máximo un divisor de la diferencia de los primos. Orientando por el lado más numeroso, bajo las hipótesis de simultaneous.md se obtienen tres criterios.

* Tres pruebas fuera de los tres mayores primos bastan en general.
* Dos fuera del mayor bastan cuando D(A)=B.
* Si D(AB)=A²+B² y los lados son coprimos, una fuera de los dos mayores recupera el defecto entero completo. Un divisor del módulo superior a k(k+1)p² ya distingue el cero.

Dos rondas de revisión adversarial por un segundo agente GPT-6 concluyeron sin objeciones. El ensayo comprueba las desigualdades y aporta un falso positivo concreto para una sola prueba sin las hipótesis de cuadrados. Los valores formales del ensayo de recuperación de t no representan ciclos.

### Bloqueo y próximo paso

El mcm grande obliga a que varias congruencias simultáneas impliquen la igualdad, pero no obliga a que alguna falle. No se ha excluido t=0. Estudiar si se puede forzar un desacuerdo en un divisor pequeño de c_p mediante la distribución de las clases de los primos del lado B. Para ℓ primo divisor de c_p, la prueba necesaria se reduce a s(B)≡p mod ℓ cuando ℓ no divide B. Si ℓ divide B la prueba falla automáticamente por coprimalidad. Si se parte de D(A)=B, este último caso ya está descartado por mcd(c_p,D(A))=1. Evitar confundir esta consecuencia automática con una obstrucción nueva.

## 22 December 2026 · External review of the defect note

[Erdős Problem a Day marked dad5kd UNVERIFIED](https://erdosproblemaday.com/submission/dad5kd). Its AI referee read the base construction and the congruence and ran the finite examples. The weighted linear sieve with its error terms and the convergence argument for the sum of inverse square roots were not independently checked. The verdict identifies no counterexample. Before claiming novelty, compare the near-return arguments in Ye and Tao with the two results separately.
