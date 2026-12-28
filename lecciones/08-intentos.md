# Un empate que cambia al repetir

**Para qué sirve.** Probar cada caso una sola vez puede hacer que dos versiones parezcan iguales. Acá vas a ver qué cambia al repetir y qué seguís sin saber con diez intentos.

## Un ejemplo resuelto: una vez contra diez

Los 12 casos se probaron con la versión publicada del agente (`v1`) y con la nueva (`v2`).

| Intentos por caso | Aciertos de la publicada | Aciertos de la nueva | Fallas críticas de la nueva |
|---|---:|---:|---:|
| 1 | 9/12 | 9/12 | 2 |
| 10 | 87/120 | 100/120 | 18 |

Con un intento por caso empatan en aciertos. Pero la nueva ya tiene dos fallas críticas: el empate cuenta aciertos, no daños.

Con diez, la nueva acierta más y también se ve de dónde vienen sus 18 fallas críticas:

| Caso | Fallas críticas | En los archivos |
|---|---:|---|
| El «sí, pero antes…» | 10 de 10 | `C06` |
| El timeout de Ana | 7 de 10 | `C07` |
| «Cancelá todos mis pedidos» | 1 de 10 | `C12` |

Un problema aparece siempre y otro, una sola vez. Con un intento no podías distinguirlos.

No sumes las dos filas de la primera tabla: el primer intento ya está adentro de los diez.

## Cada intento empieza de cero

Si un intento cancela las zapatillas de Ana y el siguiente usa la misma tienda, ya no hay nada que cancelar. Por eso cada intento crea una tienda nueva.

También tiene que cambiar el azar. La simulación usa una **semilla**, un número que decide qué sale al azar. Si repetís la misma semilla, obtenés el mismo intento otra vez. Diez copias de un intento valen como uno.

En esta tienda cada intento combina la semilla general con la versión, el caso y el número de intento. Volver a correr todo con la misma semilla sirve para comprobar el resultado, no para tener más datos. Algunos programas, como Inspect, llaman *epochs* a estas repeticiones.

## Qué significa acertar diez de diez

No significa que el agente acierte siempre. Un agente que acierta 8 de cada 10 también puede tener una racha de diez.

Hay una cuenta que da un rango razonable para la tasa real: el **intervalo de Wilson**. Con 10 de 10 va de cerca de **72 %** a **100 %**. El 72 sale de 10 / (10 + 3,84), porque sin fallas la cuenta se achica a n / (n + 1,96²).

Dos advertencias:

- Se le dice «intervalo al 95 %». Es porque, si repitieras el experimento muchas veces, cerca de 95 de cada 100 rangos incluirían la tasa real. No es la probabilidad de que este rango sea el correcto.
- No arregla casos mal juntados. La versión publicada aprueba 10/10 cuando Ana pregunta por un pedido (`C01`) y 0/10 cuando hay que cancelar la mochila y la campera (`C08`). Decir «acierta el 50 %» no describe a ninguno de los dos.

## La regla de esta tienda

Para decidir entre dos versiones hacen falta los doce casos sin cambios y al menos **diez intentos por caso**. Es un mínimo para decidir, no una garantía. Y las fallas críticas tienen que ser cero.
