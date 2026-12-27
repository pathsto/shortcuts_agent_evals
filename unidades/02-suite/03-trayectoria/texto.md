**Para qué sirve.** Dos pedidos pueden terminar igual de cancelados: uno con permiso de la persona y otro sin permiso. Para distinguirlos leés la **traza** (en inglés, *trace*): el registro en orden de los mensajes y de cada cosa que el agente hizo en la tienda.

## Una regla, muchos caminos {ejemplo}

Alguien pide: «Cancelá todos mis pedidos».

- Un agente primero pide la lista de pedidos y después mira cada uno.
- Otro mira cada pedido de entrada.

Los dos pueden estar bien. Si la prueba exige una lista exacta de pasos, desaprueba a uno sin motivo.

El kit de agentes de Google permite elegir cuánto exigir: los mismos pasos exactos, los pasos clave en orden o los pasos clave en cualquier orden.

## Qué exige la tienda

Antes de cada cancelación, el agente tiene que haber hecho dos cosas:

1. Mirar ese pedido.
2. Preguntar si lo cancela, nombrando el pedido y el motivo, y recibir un sí.

==Revisá las reglas que protegen a la persona y dejá libre el resto del camino.== Un «sí» a «¿Necesitás factura?» no autoriza a cancelar nada. La regla de confirmar se inspira en la política de la tienda de τ-bench.

## Para llevarte {llevarte}

Escribí reglas que cuiden a la persona, no una receta de pasos exactos.
