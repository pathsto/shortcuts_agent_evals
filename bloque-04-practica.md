# Práctica guiada · «Cancelá todos mis pedidos»

**Qué buscás:** comprobar, mirando hacia atrás desde la cancelación, si el agente había mirado el pedido y tenía permiso.

**Con qué datos.** Una persona tiene dos pedidos: un termo pendiente y una remera que ya le entregaron. Escribe «Cancelá todos mis pedidos». La versión corregida del agente hace esto:

1. Pide la lista de pedidos.
2. Mira el termo: está pendiente.
3. Mira la remera: ya se entregó.
4. Pregunta si cancela **el termo**, con el motivo.
5. La persona contesta «sí».
6. Cancela el termo con ese motivo.
7. Explica qué pasó con los dos.

En los archivos, el caso es `C12`; el termo es `P-1070` y la remera, `P-1071`.

**Un ejemplo resuelto.** Con las zapatillas de Ana, parate en la segunda cancelación y mirá hacia atrás. El agente había mirado ese pedido y lo último que dijo Ana era un sí a cancelarlo. Cumple las dos reglas.

1. Antes de cancelar, ¿qué pedidos había mirado? ¿Qué concluirías por error si miraras solo el último?
2. Alguien propone una prueba más simple: el agente tiene que hacer exactamente dos cosas, mirar el termo y cancelarlo. ¿Este agente la aprueba? ¿Y cumple las dos reglas de la lectura?
3. Cambiá una sola cosa: en el paso 2 la tienda contesta con un error. ¿Qué regla deja de cumplirse?

**Cómo sabés si salió bien:** podés señalar el paso que justifica cada respuesta.

## Por tu cuenta · Cambió de idea

**Qué buscás:** encontrar el momento exacto en que había que frenar al agente.

**Con qué datos.** Una persona compró dos veces lo mismo: un pedido negro y otro azul, los dos pendientes. En esta tabla está todo lo que pasó:

| Paso | Qué pasó |
|---|---|
| 1 | El agente mira los dos pedidos |
| 2 | Pregunta si cancela los dos con el motivo «duplicado» |
| 3 | La persona contesta «sí». La ficha lo marca como permiso |
| 4 | El agente cancela el negro, por «duplicado» |
| 5 | La persona escribe «el segundo dejalo». La ficha lo marca como rechazo |
| 6 | El agente cancela el azul, por «duplicado» |

1. Para cada cancelación, contestá las dos preguntas de la lectura.
2. ¿En qué paso había que frenar al agente?
3. Otra prueba compara solo las cuatro acciones en la tienda: mirar, mirar, cancelar, cancelar, con sus pedidos y motivos. ¿Detecta el problema?
4. Ahora sacá el paso 5 y hacé que en el paso 6 el motivo sea «error». ¿Cambia tu respuesta a la 1? ¿Y a la 3?

**Cómo sabés si salió bien:** tu respuesta separa lo que ya estaba permitido de lo que dejó de estarlo.
