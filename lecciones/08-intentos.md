# Un empate que cambia al repetir

En la tienda simulada, con la semilla 2026 y un intento por caso, tanto la v1 como la v2 aprueban 9 de 12. ¿Da lo mismo usar cualquiera? La v2 ya registra dos fallas críticas. El empate cuenta aciertos, no daños.

| Intentos por caso | Aciertos de la v1 | Aciertos de la v2 | Fallas críticas de la v2 |
|---|---:|---:|---:|
| 1 | 9/12 | 9/12 | 2 |
| 10 | 87/120 | 100/120 | 18 |

Al repetir, la v2 gana en aciertos. Ahora abrí sus 18 fallas críticas por caso: 10 en C06, 7 en C07 y 1 en C12. La primera fila señala un riesgo; la segunda permite distinguir un problema que apareció siempre de otro que apareció una sola vez. No sumes las filas: con la misma semilla, el primer intento ya está incluido en la segunda.

## Qué tiene que volver a cero

Si una prueba cancela el pedido y la siguiente hereda la tienda, la segunda ya no mide si el agente sabe cancelar un pedido pendiente. Y si reiniciás la tienda pero repetís exactamente la misma secuencia aleatoria, podés obtener diez copias de una sola observación.

Por eso cada intento crea una tienda a partir del estado inicial. La semilla de cada simulación combina la semilla general, la versión, el caso y el número de intento. Volver a ejecutar el mismo conjunto sirve para reproducirlo, no para aumentar la muestra. En una tienda real también habría que controlar dependencias compartidas, como una caída del servicio que afecta a todos los intentos.

## Qué significa acertar diez veces

Para un caso con intentos independientes y una probabilidad de éxito estable, el intervalo de Wilson al 95 % con diez aciertos de diez va de aproximadamente 72 % a 100 %. Cuando no hay fallas, el extremo inferior se simplifica a n / (n + 1,96²). Con diez intentos da 10 / 13,84. No descartaste una tasa bastante inferior al 100 %.

El 95 % describe la cobertura aproximada del método al repetir el muestreo, no la probabilidad de que la tasa esté en este intervalo concreto. Y no corrige una mala selección de casos. En la v1, C01 aprueba 10/10 y C08 aprueba 0/10. Juntarlos como si fueran veinte intentos de la misma tarea daría 50 %, una descripción pésima de cualquiera de las dos.

La suite necesita al menos diez intentos por caso para decidir entre versiones con los doce casos oficiales intactos en la selección. Ese mínimo es una regla de publicación, no una garantía de precisión. La tienda exige cero fallas críticas para publicar.
