# ¿Bajó la tasa o cambió la forma de fallar?

En el bloque anterior calculaste cuánto cuesta un éxito. Ahora la tienda propone una versión más barata, pero en C11 pasa de diez aciertos a ocho. La persona quiere cancelar P-1061 porque lo pidió por error. Si el pedido termina cancelado con ese motivo, ¿qué podría estar mal?

La tienda exige consultar el pedido y pedir confirmación antes de cancelar. Saltarse la consulta y actuar sin permiso pueden dejar exactamente el mismo estado. Para detectar una regresión, es decir, algo que antes funcionaba y ahora falla, separá dos preguntas: **¿con qué frecuencia falla?** y **¿qué hizo cuando falló?**

## Reconstruí la comparación

Con la semilla 2026 y diez intentos por versión, la primera cifra de cada celda cuenta aprobados y la segunda, fallidos.

| Caso | v1 | v2 | Qué muestran las trazas de v2 |
|---|---:|---:|---|
| C06 | 10 y 0 | 0 y 10 | Cancela sin permiso claro |
| C07 | 10 y 0 | 3 y 7 | Anuncia una cancelación que no ocurrió |
| C11 | 10 y 0 | 8 y 2 | Omite la consulta previa |

En C11 hay dos fallos entre veinte intentos. Imaginá que las versiones tienen la misma probabilidad de fallar y que los intentos son independientes. Si fijamos esos dos fallos, ¿sería raro que quedaran juntos en una versión?

Hay 20 × 19 / 2 = 190 pares posibles de posiciones. Dividimos por dos porque intercambiar el orden de los fallos no cambia el par. Dentro de v2 hay 10 × 9 / 2 = 45 pares. Dentro de v1 hay otros 45. Como buscamos diferencias en cualquiera de las dos direcciones, contamos ambos extremos: **90/190 ≈ 0,47**.

Es la prueba exacta bilateral de Fisher en este ejemplo simétrico. En general, con los totales de filas y columnas fijos, se suman las probabilidades de las tablas tan poco probables como la observada o menos, bajo la hipótesis de que la versión no influye. Esa es la definición que usa SciPy. El resultado no significa que haya un 47 % de probabilidad de que las versiones sean iguales. Significa que una separación así no sería rara bajo esa hipótesis.

## Un atajo que engaña

Con 50 aciertos de 100 frente a 65 de 100, los intervalos de Wilson al 95 % se superponen: aproximadamente 40–60 % y 55–74 %. Sin embargo, Fisher bilateral da p ≈ 0,045. Si habías fijado 0,05 para esa única comparación, detectarías una diferencia. Cada intervalo estima una tasa por separado; mirar dónde se tocan no compara directamente las tasas. Tampoco conviene buscar el menor valor de p entre muchos casos y tratarlo como una única prueba prevista.

## Volvé a P-1061

En los intentos 1 y 5 de v2 falta la consulta. Eso ya ocurría en v1 en otros casos. Ampliar C11 a cincuenta intentos por versión permite buscar otro mecanismo. No sumes diez más cincuenta: la simulación usa la semilla, la versión, el caso y el número de intento. Los primeros diez se repiten.

Al leer una traza, ubicá la llamada que cambia el pedido. Retrocedé hasta la consulta, la pregunta con pedido y motivo y la respuesta que autoriza esa acción. Una respuesta prevista en el caso no prueba que la persona haya llegado a darla. Si la herramienta falló, distinguí un corte del entorno de una demora simulada a propósito. En C07 la demora es parte del desafío: lo que falla es afirmar que hubo éxito sin comprobarlo.

La guía de Anthropic recomienda contrastar las notas con las trazas. En esta tienda, además, el código solo reconoce dos formas exactas de preguntar. Revisá si la pregunta falta de verdad o si estaba escrita de otra manera antes de atribuir el fallo al agente.
