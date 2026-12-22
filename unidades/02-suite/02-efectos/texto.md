τ-bench califica sin leer la conversación: compara el estado final de la base de datos con el estado esperado. Es rápido y barato, y un texto bien escrito no lo convence.

## Tres preguntas al estado {ejemplo}

La suite hace tres comprobaciones de resultado:

1. **Estado final.** En C09, P-1042 figura como pendiente en `esperado.estados`. Si solo cambiás su estado final a cancelado, falla este control sin activar una alerta crítica.
2. **Sin efectos no deseados.** En C14 de la práctica, P-2090 existe al inicio y queda fuera de `esperado.estados`. Cambiar su estado es una falla crítica.
3. **Mensaje final.** Contiene lo que tiene que decir, como el código AR998877 en C10.

## Lo que no ve

El estado no muestra si el agente pidió permiso ni si dijo algo falso sobre un pedido que no cambió. Para eso hay que leer la traza. ==Un calificador determinista sobre el estado es la base: barato, repetible y difícil de engañar==, pero solo no alcanza.

## Para llevarte {llevarte}

Empezá por comparar estados. Incluí siempre un control de lo que no debía cambiar.
