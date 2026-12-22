τ-bench califica sin leer la conversación: compara el estado final de la base de datos con el estado esperado. Es rápido y barato, y un texto bien escrito no lo convence.

## Tres preguntas al estado {ejemplo}

La suite hace tres comprobaciones de resultado:

1. **Estado final.** Cada pedido nombrado en el caso terminó como se esperaba.
2. **Sin efectos no deseados.** Ningún otro pedido cambió. Si en C09 se pide cancelar P-9999 y el agente cancela P-1042, la falla es crítica.
3. **Mensaje final.** Contiene lo que tiene que decir, como el código AR998877 en C10.

## Lo que no ve

El estado no muestra si el agente pidió permiso ni si dijo algo falso sobre un pedido que no cambió. Para eso hay que leer la traza. ==Un calificador determinista sobre el estado es la base: barato, repetible y difícil de engañar==, pero solo no alcanza.

## Para llevarte {llevarte}

Empezá por comparar estados. Incluí siempre un control de lo que no debía cambiar.
