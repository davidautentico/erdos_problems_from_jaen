# Diario del 142

## 2026-12-21 · Selección y alcance

Contrasté [el catálogo](https://erdosproblemaday.com/problem/142) con [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) (142 abierto, actualización 2025-08-31). Descarté el [813](https://erdosproblemaday.com/problem/813) por la comprobación en Lean de la parte superior publicada el 19 de diciembre. Elegí el 142 por la posibilidad de verificar umbrales finitos. No hay una clasificación objetiva de dificultad. La [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) distingue la equivalencia asintótica de las cotas superiores. La ficha recoge avances de octubre de 2026 en cotas superiores de la familia 159 de OpenAI. No encontré una equivalencia completa.

## 2026-12-21 · Intentos y revisión

Partí de múltiplos de un primo p próximo a k para cortar progresiones de paso menor que p. El paso p permite progresiones paralelas que evitan esos múltiplos. Al invertir el argumento, los puntos eliminados deben ocupar varias clases distintas módulo p. Busqué resultados sobre «mixed van der Waerden numbers», k=r y cotas para compuestos. La referencia de comparación es [Maran et al., 2018, tabla 1](https://doi.org/10.1216/RMJ-2018-48-3-885). La búsqueda no certifica prioridad.

La primera cuenta reservaba k/2 de déficit adicional al detectar un hueco compuesto. El subagente de revisión observó que solo daba t ≤ k/2+g−1, insuficiente para el objetivo intermedio (k+g)/2 cuando g>2. Sustituí esa estimación por bloques disjuntos de coste k. El revisor propuso también usar paridad en vez de contar cambios de residuo. Revisó la versión corregida, incluidos los extremos y t>p, sin objeciones pendientes. Es revisión interna con IA. Véase la [prueba](proofs/diagonal.md).

La búsqueda exhaustiva dio W(4)=12, W(6)=28 y W(8)=52. Son controles del modelo fuera de la hipótesis del teorema. Para los compuestos admisibles hasta 1002 se comprobó la comparación aritmética, sin enumerar sus conjuntos.

**Bloqueo.** Con k fijo, dividir un intervalo largo en bloques de longitud W solo da una densidad superior constante 1−k/W, salvo el resto. Al volver a dividir, las restricciones pueden contar las mismas eliminaciones. La prueba necesita que haya como máximo k−1 eliminaciones y pierde el control de la paridad cuando hay muchos bloques malos.

**Siguiente paso.** Para precisar el umbral, clasificar el caso de una sola lista disjunta cuando t≥g+2. Fuera de su ampliación quedan dos tramos de paridad constante. Determinar qué clases de paso p pueden cubrir simultáneamente dadas las dos cotas de los extremos. Para la equivalencia a k fijo sigue faltando un argumento que conecte escalas.

## 2026-12-21 · Envío

[Versión enviada](https://github.com/davidautentico/erdos_problems_from_jaen/tree/91c92e5670273412cee5cfba0da3673c8ea0036a/problems/142). El formulario confirmó la recepción con identificador `j6nvfu`, categoría parcial, firma David Rosa y declaración de uso de IA. Pendiente de dictamen.
