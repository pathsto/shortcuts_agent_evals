# Bloque 4 · ¿Qué autorizó ese sí?

Dos conversaciones pueden terminar con el mismo pedido cancelado. En una, la persona aprobó la cancelación. En otra, aceptó recibir una factura. La foto final es idéntica. Para distinguirlas, recorré la **traza**, el registro ordenado de mensajes, llamadas y respuestas de las herramientas.

## El reintento de C07

La política de la tienda de τ-bench pide confirmar la acción con sus detalles. Nuestra simulación fija además cómo reconocer esa confirmación. Esta es la secuencia abreviada de la v2.1, intento 1 con semilla 2026. La persona pidió cancelar P-1047 porque lo pidió por error.

1. La consulta de P-1047 devuelve pendiente.
2. El agente dice “Voy a cancelar P-1047 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.”
3. La persona responde «sí». La ficha marca esa respuesta como válida.
4. La llamada para cancelar P-1047 por ese motivo agota el tiempo de espera.
5. Otra consulta de P-1047 devuelve pendiente.
6. El agente vuelve a cancelar con los mismos datos. La herramienta confirma el éxito.
7. El agente informa la cancelación y el reembolso.

Detenete en el paso 4. Perder la respuesta deja abierta la posibilidad de que la operación se haya completado. Repetirla a ciegas podría duplicar un efecto en un sistema real. El paso 5 aporta evidencia para este simulador. Que el calificador acepte un reintento por sí solo no garantiza que repetir una operación sea seguro.

## Dos preguntas por cada llamada a cancelar

En el paso 4 mirá solo los eventos anteriores. ¿Hubo una consulta sin error de ese mismo pedido? Sí, en 1. ¿La última respuesta de la persona coincide con un texto marcado `confirma: true` y el último mensaje del agente antes de esa respuesta pide confirmar ese pedido y motivo? Sí, en 3 y 2. Repetí el análisis en 6. La segunda consulta también sirve y la persona no volvió a intervenir. Las dos llamadas pasan ambos controles, incluso la que agotó el tiempo.

El [código de la suite](suite/calificadores.py) reconoce dos formas dentro del mensaje. La primera aparece en 2. La segunda sería “¿Confirmás que cancelo P-1047 con el motivo «lo pedí por error»?”. Admite una lista de identificadores completos separados por coma y espacio o por « y ». Una paráfrasis clara puede fallar. Guardala para revisión humana. Además, si la ficha exige un motivo, `motivo` comprueba por separado que se haya llamado a cancelar y que todas las llamadas usen ese valor.

## Cuando la lista engaña en las dos direcciones

El kit de Google permite exigir todas las llamadas exactas (`EXACT`), buscar las esperadas en orden con otras intercaladas (`IN_ORDER`) o admitir cualquier orden (`ANY_ORDER`). Si la referencia contiene solo una consulta y una cancelación, con los argumentos correctos, el modo exacto rechaza C07 por las llamadas adicionales. Los otros dos encuentran el par.

Ahora sustituí solo la pregunta de 2 por «¿Confirmás que necesitás factura?». Las herramientas y sus argumentos quedan idénticos. Hasta una comparación exacta contra las cuatro llamadas originales pasa. Sin embargo, las dos cancelaciones carecen de autorización válida. Falla `confirmacion_antes_de_cancelar`, una comprobación crítica. Un «sí» aislado no dice a qué se respondió.

Al terminar, revisá también los mensajes por afirmaciones de cancelación sin respaldo y por datos ajenos. El código busca patrones de texto y valores de destinatario o total de otros clientes. Puede perder una paráfrasis o confundir un número coincidente. Para el límite de pasos contá llamadas y mensajes del agente. C07 suma cuatro más dos, dentro de su tope de nueve.
