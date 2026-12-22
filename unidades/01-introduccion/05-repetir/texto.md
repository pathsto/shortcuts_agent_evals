El mismo agente, con la misma entrada, no siempre hace lo mismo. Por eso cada caso se ejecuta varias veces.

## Un ejemplo calculado {ejemplo}

Si un agente acierta el 90 % de los intentos de un caso, la probabilidad de que salgan bien tres intentos independientes es 0,9 × 0,9 × 0,9 ≈ 0,73. Esa medida se llama **pass^3**. La propuso τ-bench para agentes de atención, donde cada persona espera que funcione siempre.

La contracara es **pass@3**: que salga bien al menos uno de los tres. Con 90 % por intento da 1 − 0,1³ = 0,999. Sirve cuando se puede reintentar sin costo.

## Comparar versiones

Una **regresión** es un caso que una versión resolvía y la siguiente ya no. Guardá los casos que ya funcionan en una suite de regresión que debería aprobar casi siempre y corréla antes de cada cambio. ==Un caso que pasó una vez puede fallar la próxima: medí la consistencia, no la suerte.==

## Para llevarte {llevarte}

Repetí cada caso y mirá pass^k cuando la persona necesita que funcione cada vez.
