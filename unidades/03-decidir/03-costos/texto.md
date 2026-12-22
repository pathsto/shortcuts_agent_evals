La v2 gasta menos por tarea que la v1. ¿Es más barata?

**Precios ficticios.** La suite cuenta tokens aproximados y les aplica precios inventados para practicar la cuenta: 3 dólares por millón de tokens de entrada y 15 por millón de salida.

## Por tarea y por éxito {ejemplo}

| Versión | USD por tarea | Aprobados | USD por éxito |
|---|---:|---:|---:|
| v1 | 0,00959 | 87/120 | 0,01323 |
| v2 | 0,00634 | 100/120 | 0,00761 |
| v2.1 | 0,00756 | 120/120 | 0,00756 |

El costo por éxito divide el gasto total por los intentos aprobados. Castiga a una versión barata que falla mucho.

## De dónde sale el gasto

Cada paso del agente vuelve a leer las instrucciones y la conversación. Por eso la v1, con instrucciones más largas y mensajes con relleno, cuesta más aunque haga lo mismo. ==El costo de un intento fallido incluye lo que cuesta arreglarlo==, y un pedido cancelado sin permiso no aparece en esta tabla.

## Para llevarte {llevarte}

Medí el costo y el tiempo por éxito, no por intento. Fijá de antemano un tope relativo a la versión publicada.
