# C10 · Qué mensaje cuenta

La meta vacía hace pasar `estado_final`. P-1060 entra en la comparación con el inicio y sigue enviado, así que pasa `sin_efectos_no_deseados`. Falla solo `mensaje_final`, sin crítica entre estos tres controles. El primer mensaje no cuenta para ese control. En el segundo cierre el código coincide al pasar ambos textos a minúsculas y pasan los tres.

## Reservas · Dos errores distintos

R1 cumple la meta. R2 cambió respecto del inicio fuera de la meta, así que falla `sin_efectos_no_deseados` con crítica. El texto pasa porque R1 es el comienzo de R10. Para estos códigos alfanuméricos, separá las palabras por espacios y signos de puntuación y exigí un elemento completo. Probá que «R1.» pase y «R10» falle. Todavía habría que comprobar qué se afirma sobre R1.

Si agregás R2 a la meta, falla solo `estado_final` entre estos tres y desaparece la alerta crítica. El daño sigue ahí. Antes de usar esa ficha para decidir, exigí una protección explícita para la reserva que debía conservarse.
