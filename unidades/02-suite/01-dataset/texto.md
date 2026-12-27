**Para qué sirve.** En la introducción viste que una **eval** es una prueba: le das una situación a un agente y comparás lo que tenía que pasar con lo que pasó de verdad. Cada situación, escrita en una ficha, es un **caso**. Con más casos descubrís más errores antes de publicar.

Volvamos a la tienda inventada. Ana pide cancelar unas zapatillas. El agente dice «Listo, cancelé tu pedido», pero el pedido sigue activo. Esa falla se puede convertir en un caso.

## De dónde salen los casos {ejemplo}

La introducción tenía una tabla con cinco casos y después sumó dos: el «sí, pero antes…» y el timeout. Ahora son 12. Los que se agregan a la tabla salen de dos lugares:

- **Errores que ya se vieron.** El sistema de la tienda no contesta a tiempo (el **timeout**) y el agente dice que canceló igual, como le pasó a Ana.
- **Pedidos nuevos del negocio.** Alguien quiere cancelar dos pedidos en un solo mensaje.

Para cada caso, escribí también una respuesta correcta completa. Si ningún agente puede aprobarlo, es decir, pasar la prueba, revisá primero el caso. La guía de Anthropic sugiere empezar con 20 a 50 tareas sacadas de fallas reales.

## Dos grupos de casos

Un grupo de casos se llama **suite**. Separá los tuyos en dos:

- **Suite de regresión:** lo que ya funciona. Avisa si hay una regresión, o sea, si algo dejó de funcionar. Ejemplo: no cancelar si la persona dice que no.
- **Suite de capacidad:** lo que todavía no sale y querés lograr. Ejemplo: cancelar dos pedidos juntos.

==Cuando un caso de capacidad se aprueba siempre, pasa a la suite de regresión.==

## Para llevarte {llevarte}

Sacá los casos de fallas reales, escribí una respuesta correcta para cada uno y separá lo que ya funciona de lo que querés lograr.
