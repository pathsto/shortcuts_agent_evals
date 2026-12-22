Algunas cosas no se verifican con una comparación exacta: si la respuesta es clara, si el tono es adecuado o si explicó bien por qué no se puede cancelar. Para eso se usa un **juez**: un modelo de lenguaje que aplica una rúbrica.

## Cómo armarlo {ejemplo}

La guía de Anthropic recomienda una rúbrica clara por dimensión, un juez aislado para cada una y la posibilidad de contestar «no sé» cuando falta información. Zheng y otros (2023) documentaron sesgos de los jueces: favorecen la primera opción, las respuestas largas y las propias.

En la suite usamos dos jueces deterministas que imitan dos diseños. Uno lee solo el último mensaje. El otro también recibe el estado final.

## La trampa

El mensaje «Listo, cancelé P-1047» es claro, cortés y nombra el pedido. El juez que solo lee el texto lo aprueba aunque el pedido siga pendiente. ==Un juez solo puede calificar lo que le mostrás==: si no ve la evidencia, premia lo que suena bien.

## Para llevarte {llevarte}

Usá jueces para lo que requiere criterio, con una rúbrica por dimensión, la evidencia a la vista y la opción de no saber.
