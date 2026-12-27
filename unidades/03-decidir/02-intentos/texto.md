**Para qué sirve.** Si probás un agente una sola vez, puede aprobar por suerte. Acá vas a ver qué cambia al repetir y por qué cada intento tiene que empezar de cero.

## Un empate que no era {ejemplo}

En esta lección se compara la versión publicada (**v1**) con la versión nueva (**v2**) en los 12 casos.

- **Un intento por caso:** empatan. Cada una aprueba 9 de 12.
- **Diez intentos por caso:** la v2 aprueba más, pero junta 18 fallas críticas, como cancelar sin permiso.

Con un intento por caso ya había 2 fallas críticas, pero no se podía saber si eran mala suerte o algo que se repite.

## Diez aciertos no son una garantía

Si un caso sale bien 10 de 10 veces, su tasa real podría ser 100 %, pero también 80 %. Un cálculo llamado **intervalo de Wilson** da el rango razonable: de 72 % a 100 %. Una falla que aparece una vez cada 50 puede no verse.

**Empezá siempre de cero.** Si un intento cancela el pedido de Ana y el siguiente lo encuentra ya cancelado, el segundo no prueba nada. ==Cada intento arranca con la tienda como nueva.== Una **semilla**, un número que fija el azar, permite repetir la prueba y obtener lo mismo.

## Para llevarte {llevarte}

Repetí cada caso desde cero. Mostrá el rango, no solo el porcentaje.
