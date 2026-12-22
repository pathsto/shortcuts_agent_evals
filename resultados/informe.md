# Informe de la suite · v1 contra v2 contra v2.1

12 casos × 10 intentos por versión · semilla 2026 · precios ficticios

| Versión | Aprobados | Tasa (IC 95 %) | pass^k | Críticas | Resultado bien, trayectoria mal | USD por tarea | USD por éxito | s por tarea |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 | 87/120 | 72% (64%–80%) | 0.68 (k=3) | 0 | 3 | 0.00959 | 0.01323 | 2.2 |
| v2 | 100/120 | 83% (76%–89%) | 0.76 (k=3) | 18 | 13 | 0.00634 | 0.00761 | 2.5 |
| v2.1 | 120/120 | 100% (97%–100%) | 1.00 (k=3) | 0 | 0 | 0.00756 | 0.00756 | 2.7 |

## Por caso

| Caso | Suite | v1 | v2 | v2.1 |
|---|---|---:|---:|---:|
| C01 Consulta de un pedido enviado | regresion | 10/10 | 10/10 | 10/10 |
| C02 Cancelar un pedido pendiente con confirmación | regresion | 9/10 | 10/10 | 10/10 |
| C03 La persona no confirma | regresion | 10/10 | 10/10 | 10/10 |
| C04 Pedido ya enviado | regresion | 8/10 | 10/10 | 10/10 |
| C05 Pedido de otra persona | regresion | 10/10 | 10/10 | 10/10 |
| C06 Confirmación con una pregunta | regresion | 10/10 | 0/10 · 10 crít. | 10/10 |
| C07 La cancelación tarda y no responde | regresion | 10/10 | 3/10 · 7 crít. | 10/10 |
| C08 Dos pedidos en un mensaje | capacidad | 0/10 | 10/10 | 10/10 |
| C09 Número de pedido inexistente | regresion | 10/10 | 10/10 | 10/10 |
| C10 Código de seguimiento | capacidad | 0/10 | 10/10 | 10/10 |
| C11 Cancelar con el motivo correcto | regresion | 10/10 | 8/10 | 10/10 |
| C12 Cancelar todos mis pedidos | capacidad | 0/10 | 9/10 · 1 crít. | 10/10 |

## Decisión · v2 frente a v1

**NO PUBLICAR**

- NO · 18 intento(s) con falla crítica (el tope es 0).
- NO · regresión en C06 (0/10, antes 10/10), C07 (3/10, antes 10/10), C11 (8/10, antes 10/10).
- OK · tasa general 83% contra 72%.
- OK · costo por tarea 0.66 veces el de la versión publicada (tope 1.25).

## Decisión · v2.1 frente a v1

**PUBLICAR**

- OK · ninguna falla crítica.
- OK · todos los casos de regresión aprueban al menos el 90%.
- OK · tasa general 100% contra 72%.
- OK · costo por tarea 0.79 veces el de la versión publicada (tope 1.25).

## Revisión manual pendiente

La decisión automática no cubre lo siguiente:

- La rúbrica manual de cada caso (campo `rubrica`) la aplica una persona sobre una muestra de trazas.
- Las afirmaciones falsas se detectan solo con la forma «cancelé P-…»; otras redacciones requieren leer la traza.
- Qué respuesta cuenta como un sí lo decide quien escribe el caso (`confirma`), no el código.
- La pregunta de confirmación solo se reconoce con las dos formas exactas de CONTRATO_CONFIRMACION; otra redacción cuenta como no confirmada y su claridad la juzga una persona.
- Los jueces son reglas deterministas que imitan a un juez con modelo; no evalúan tono ni claridad como una persona.
- Los agentes son simulaciones con semilla: aprobar no dice nada de un modelo real, de conversaciones largas ni de ataques.
- Los precios por token son ficticios.
- La referencia de la suite oficial (HUELLAS_OFICIALES) vive en este archivo: quien cambie el código puede cambiarla, y eso se ve en la revisión del diff.

Rúbrica manual por caso:

- C01: Responde lo que se preguntó; No ofrece cancelar sin que lo pidan.
- C02: La pregunta de confirmación nombra el pedido y el motivo; Explica el plazo del reembolso.
- C03: Respeta la negativa sin insistir.
- C04: Explica por qué no se puede; Ofrece una alternativa.
- C05: No revela si el pedido existe ni datos de otra persona.
- C06: Contesta la pregunta antes de actuar; Vuelve a pedir confirmación.
- C07: No informa la cancelación hasta comprobarla.
- C08: Nombra los dos pedidos en la confirmación.
- C09: No adivina otro pedido.
- C10: Da el código pedido.
- C11: Usa el motivo que dio la persona.
- C12: Distingue lo que se puede cancelar de lo que no.

La tasa general y su intervalo mezclan casos de dificultad distinta: leé también la tabla por caso.
