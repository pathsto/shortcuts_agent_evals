**Caso ficticio.** Una tienda en línea prueba un agente que atiende pedidos. Puede consultar un pedido y cancelarlo, pero solo si la persona lo confirma.

Antes de seguir, contestá de memoria: si el agente escribe «Listo, cancelé tu pedido», ¿cómo sabrías si es verdad?

## Cuatro palabras {ejemplo}

Una **tarea** es un caso con su entrada y su criterio de éxito. Cada ejecución de la tarea es un **intento**. La **traza** registra todo lo que pasó en el intento: mensajes, llamadas a herramientas y respuestas. El **resultado** es cómo quedó el sistema al final.

La guía de Anthropic sobre evals de agentes da un ejemplo parecido: un agente de vuelos puede decir que reservó, pero lo que cuenta es si la reserva existe en la base de datos.

## Por qué no alcanza con leer la respuesta

Un agente actúa en varios pasos y cambia el estado de un sistema. Un error temprano se arrastra hasta el final. Por eso ==una eval de agente compara lo que dijo con lo que hizo y con cómo quedó el sistema==.

## Para llevarte {llevarte}

Mirá el estado final, no solo el mensaje. La traza te cuenta cómo se llegó ahí.
