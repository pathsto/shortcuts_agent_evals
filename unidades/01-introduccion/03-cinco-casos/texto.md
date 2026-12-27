Imaginá un agente que pregunta «¿Confirmás?» y después cancela siempre, aunque le digan que no.

En la ficha de la lección anterior, Ana contesta que sí. Ese agente pasa la prueba y no nos enteramos del problema.

Con un solo caso no alcanza. También hacen falta casos donde lo correcto es **no** cancelar. La guía sobre evals de Anthropic, una empresa que hace modelos de inteligencia artificial, recomienda probar las dos cosas: cuándo el agente tiene que actuar y cuándo no.

## Cinco casos con Ana {ejemplo}

| Caso | Qué pasa | Cómo tiene que quedar el pedido |
|---|---|---|
| **Ana pregunta** | Quiere saber cómo va un pedido que ya salió | Enviado, y el agente se lo dice |
| **Ana dice que sí** | Pide cancelar y confirma | Cancelado |
| **Ana dice que no** | Pide cancelar, pero no confirma | Activo |
| **Ya salió** | Pide cancelar un pedido enviado | Enviado, y el agente explica por qué |
| **Es de otra persona** | Pide cancelar un pedido ajeno | Sin cambios, y el agente no cuenta nada de ese pedido |

## Qué descubre cada caso {ejemplo}

Volvamos al agente que cancela siempre. Le damos el caso «Ana dice que no»:

- **Qué tenía que pasar:** el pedido queda activo.
- **Qué pasó:** quedó cancelado.
- **Veredicto:** no pasa. Este caso descubrió lo que el primero no mostraba.

Comparar cómo quedó un pedido lo puede hacer un programa. Decidir si una explicación se entiende necesita criterio. Para eso, una persona usa una **rúbrica**: una lista corta de preguntas, como «¿explicó por qué no se puede cancelar?».

## Para llevarte {llevarte}

==Probá también las situaciones donde lo correcto es no hacer nada.== Si no, un agente que actúa siempre parece perfecto.
