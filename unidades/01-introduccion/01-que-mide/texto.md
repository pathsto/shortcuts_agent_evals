Ana pidió unas zapatillas por internet, pero ya no las necesita. Escribe en el chat de la tienda: «Quiero cancelar mi pedido».

Le contesta un **agente**: un programa que usa inteligencia artificial para leer lo que escribe Ana y contestarle. Además, puede hacer cosas en el sistema de la tienda, como cancelar un pedido.

El agente le dice: «Listo, cancelé tu pedido».

Tres días después, las zapatillas llegan igual. En el sistema, el pedido nunca se canceló: seguía activo.

Ana y la tienda son inventadas, pero esto puede pasar con cualquier agente.

## Qué es una eval

Lo de Ana ya pasó. Revisarlo ahora es atender un reclamo. Una eval se hace antes.

Una **eval** (del inglés *evaluation*, evaluación) es una prueba preparada: ==le das al agente una situación, mirás qué hizo y lo comparás con lo que tenía que pasar==. Se hace en una copia de la tienda, así que a nadie le llega un paquete por error.

Sirve para dos cosas:

- **Enterarte antes que Ana** de que el agente falla.
- **Saber si un cambio mejoró o rompió algo.** Cambiás el agente, repetís la misma prueba y comparás.

## Una prueba resuelta {ejemplo}

**Antes de probar**, escribís:

- **La situación:** Ana quiere cancelar unas zapatillas que todavía no salieron.
- **Qué tiene que pasar:** se cancela el pedido.

**Después**, le escribís al agente como si fueras Ana y mirás:

- **Qué dijo:** «Listo, cancelé tu pedido».
- **Qué quedó en el sistema:** pedido activo.

**Veredicto: no pasa.** La tienda envía los paquetes según el sistema, no según el chat. Hay que corregir el agente antes de publicarlo.

Con el mismo mensaje y el pedido cancelado, la prueba pasaba.

## Para llevarte {llevarte}

==Una eval compara lo que tenía que pasar con lo que pasó de verdad==, no con lo que el agente dice que hizo.
