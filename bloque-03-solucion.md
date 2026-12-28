# El código que desaparece

1. El pedido empezó enviado y quedó enviado. La ficha no pide ningún cambio, así que se compara con cómo empezó.
2. **Cómo quedó el pedido** (`estado_final`): pasa. **Que no cambie nada más** (`sin_efectos_no_deseados`): pasa. **El último mensaje** (`mensaje_final`): falla, porque «Ya salió» no tiene el código. El primer mensaje no cuenta para este control. No hay fallas críticas entre estos tres.
3. Cambia solo el control del mensaje, que ahora pasa. El programa no distingue mayúsculas de minúsculas: `ar998877` y `AR998877` son iguales para él.

## Las dos reservas

**1. Los controles.** `R1` quedó liberada, como decía la ficha: el primer control pasa. `R2` también se liberó, y nadie lo pidió: el segundo control falla y es crítico. El tercero pasa, y ahí está el error de la prueba.

**2. El control que se equivoca.** El programa busca `R1` y lo encuentra adentro de `R10`. Para arreglarlo, separá el mensaje en palabras, usando los espacios y los signos de puntuación, y exigí que una sea exactamente `R1`. «R1.» tiene que pasar; «R10», fallar. Igual quedaría por revisar qué dice el mensaje sobre esa reserva.

**3. Si la ficha nombra también a `R2`.** Falla solo el primer control y desaparece el aviso crítico. La persona perdió su reserva igual. Antes de usar esa ficha para decidir si publicás, hacé que perder una reserva que había que conservar siga siendo crítico.
