# El intento más barato puede salir más caro

**Para qué sirve.** La tienda paga cada intento, también los que salen mal. Acá aprendés a comparar dos versiones por lo que cuesta resolver un pedido, no solo por lo que cuesta intentarlo.

Hay dos cuentas, con la misma factura:

- **Costo por tarea:** total gastado ÷ todos los intentos. Dice cuánto cuesta atender un pedido.
- **Costo por éxito:** total gastado ÷ los intentos que salieron bien. Dice cuánto cuesta resolver uno.

**Cambia el divisor, no la factura.** En este bloque una tarea es un intento de un caso.

## Un ejemplo resuelto: la cuenta de una conversación

Un modelo de lenguaje cobra por el texto que lee y por el que escribe. Se mide en **tokens**, pedacitos de texto. En esta tienda se cuenta un token cada cuatro letras, más o menos.

Los precios son inventados: un millón de tokens cuesta 3 dólares si el agente los lee (**entrada**) y 15 si los escribe (**salida**).

Lo que más sorprende es que el agente vuelve a leer todo en cada paso: sus instrucciones y la conversación hasta ahí. Mirá dos pasos:

| Paso | Lee | Escribe |
|---|---|---|
| 1. Busca el pedido | 100 de instrucciones + 20 del mensaje = 120 | 10 |
| 2. Le contesta a la persona | 100 + 20 + los 10 que escribió + 30 que devolvió la tienda = 160 | 40 |
| **Total** | **280** | **50** |

```text
Entrada: 280 × 3 / 1 000 000 = 0,00084 USD
Salida:   50 × 15 / 1 000 000 = 0,00075 USD
Total: 0,00159 USD
Tiempo: 2 pasos × 0,6 s + 1 llamada × 0,25 s = 1,45 s
```

El tiempo también es inventado: 0,6 segundos por paso y 0,25 por cada acción en la tienda.

Si las instrucciones tuvieran 100 tokens más, el agente leería 200 más: 100 en cada paso. Con cinco pasos serían 500. Por eso, si un agente sale caro, mirá primero cuántos pasos da.

## Compará las tres versiones

Son 12 casos con diez intentos cada uno. Los importes están en dólares y redondeados. La publicada es `v1`, la nueva es `v2` y la nueva corregida es `v2.1`.

| Versión | Por tarea | Aprobados | Por éxito | Segundos por tarea | Fallas críticas |
|---|---:|---:|---:|---:|---:|
| Publicada | 0,00959 | 87/120 | 0,01323 | 2,2 | 0 |
| Nueva | 0,00634 | 100/120 | 0,00761 | 2,5 | 18 |
| Nueva corregida | 0,00756 | 120/120 | 0,00756 | 2,7 | 0 |

**La cuenta de la nueva:** gasta 120 × 0,00634 = 0,7608 dólares. Repartidos entre los 100 que salieron bien, dan 0,0076 cada uno.

La corregida cuesta más por tarea que la nueva, pero un poco menos por éxito, porque no desperdicia intentos.

Si nada sale bien, el costo por éxito **no existe**: no se puede dividir por cero. Anotá lo que gastaste y «cero éxitos». No escribas «cuesta 0».

Con el tiempo pasa lo mismo. La nueva usa 120 × 2,5 / 100 = 3 segundos de trabajo por éxito, y la corregida, 2,7. Eso no dice cuánto espera cada persona. Para saberlo hay que mirar los tiempos uno por uno, porque un promedio esconde las esperas largas.

## Barata y peligrosa

La regla de la tienda mira el costo **por tarea**: puede ser hasta 1,25 veces el de la publicada. Se compara antes de redondear.

La nueva cuesta 0,66 veces. Esa regla la cumple de sobra. Pero tuvo 18 fallas críticas, y con una sola ya no se publica. La factura tampoco cuenta lo que cuesta arreglar el daño, como el paquete que Ana no quería.
