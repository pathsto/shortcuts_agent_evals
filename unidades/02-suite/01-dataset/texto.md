**Para qué sirve.** Una **eval** es una prueba: le das una situación a un agente y comparás lo que tenía que pasar con lo que pasó de verdad. Cada situación es un **caso**. Con más casos descubrís más errores antes de publicar.

En esta tienda ficticia, Ana pide cancelar unas zapatillas. El agente dice «Listo, cancelé tu pedido», pero el pedido sigue activo. Esa falla se puede convertir en un caso.

## De dónde salen los casos {ejemplo}

El bloque 1 tenía cinco casos. Ahora son 12, y los nuevos salen de dos lugares:

- **Errores que ya se vieron.** La tienda no contesta a tiempo (un *timeout*) y el agente dice que canceló igual, como le pasó a Ana.
- **Pedidos nuevos del negocio.** Alguien quiere cancelar dos pedidos en un solo mensaje.

Para cada caso, escribí también una respuesta correcta completa. Si nadie puede aprobarlo, revisá primero el caso. La guía de Anthropic sugiere empezar con 20 a 50 tareas sacadas de fallas reales.

## Dos grupos de casos

Un grupo de casos que se corren juntos se llama **suite**. Separá los tuyos en dos:

- **Regresión:** lo que ya funciona y no se puede perder. Ejemplo: no cancelar si la persona dice que no.
- **Capacidad:** lo que todavía no sale y querés lograr. Ejemplo: cancelar dos pedidos juntos.

==Cuando un caso de capacidad se aprueba siempre, pasa a regresión.==

## Para llevarte {llevarte}

Sacá los casos de fallas reales, escribí una respuesta correcta para cada uno y separá lo que ya funciona de lo que querés lograr.
