Ana pidió unas zapatillas por internet, pero ya no las necesita. Escribe en el chat de la tienda: «Quiero cancelar mi pedido».

Le contesta un **agente**: un programa que usa inteligencia artificial para leer lo que escribe Ana y contestarle. Además, puede hacer cosas en el sistema de la tienda, como cancelar un pedido.

El agente le dice: «Listo, cancelé tu pedido».

Tres días después, las zapatillas llegan igual. En el sistema de la tienda, el pedido nunca se canceló: seguía activo.

La tienda y Ana son inventadas. El problema puede pasar en cualquier lugar donde un agente haga cosas por alguien.

## Qué es una eval

Lo de Ana ya pasó. Revisarlo ahora es atender un reclamo. Una eval se hace antes.

Una **eval** (del inglés *evaluation*, evaluación) es una prueba preparada: ==le das al agente una situación, mirás qué hizo y lo comparás con lo que tenía que pasar==. Se hace en una copia de la tienda, así que a nadie le llega un paquete por error.

Sirve para dos cosas:

- **Enterarte antes que Ana** de que el agente falla.
- **Saber si un cambio mejoró o rompió algo.** Cambiás el agente, repetís la misma prueba y comparás.

## Una prueba resuelta {ejemplo}

**Antes de probar**, escribimos una situación igual a la de Ana y lo que tiene que pasar:

- **Situación de prueba:** Ana quiere cancelar unas zapatillas que todavía no salieron.
- **Qué tiene que pasar:** el pedido queda cancelado.

**Después**, le escribimos al agente como si fuéramos Ana y miramos:

- **Qué dijo el agente:** «Listo, cancelé tu pedido».
- **Qué quedó en el sistema:** el pedido sigue activo.

**Veredicto: no pasa la prueba.** El pedido tenía que quedar cancelado y sigue activo. El mensaje suena bien, pero la tienda envía los paquetes según el sistema, no según el chat.

Ahora se puede corregir el agente antes de que atienda a alguien.

## ¿Y si hubiera quedado cancelado? {ejemplo}

Si el pedido hubiera quedado cancelado, la prueba pasaba. El agente habría escrito el mismo mensaje: lo que cambia es lo que hizo en el sistema.
