# El intento más barato no siempre resuelve más por dólar

La tienda paga por cada intento, incluso por el que termina en una cancelación incorrecta. Si dividís la factura por todos los intentos, sabés cuánto cuesta atender una solicitud. Si la dividís solo por los aprobados, sabés cuánto gastaste por cada tarea que pasó la evaluación. **Cambia el divisor, no la factura.**

## Reconstruí la factura

En esta simulación, una tarea es un intento de un caso. El agente vuelve a leer sus instrucciones y el historial en cada paso, sea un mensaje o una llamada a una herramienta. Los precios y tiempos son ficticios: un millón de unidades de texto cuesta 3 dólares de entrada o 15 de salida. La suite estima una unidad, o token, por cada cuatro caracteres aproximadamente.

Imaginá dos pasos con 100 unidades de instrucciones. Antes del primero hay 20 unidades de historial. El agente emite una llamada de 10, la herramienta devuelve 30 y el agente responde con 40. En el primer paso lee 120; en el segundo lee 100 + 20 + 10 + 30 = 160. La llamada cuenta como salida al emitirla y como parte de la entrada al releerla.

```text
Entrada: 280 × 3 / 1 000 000 = 0,00084 USD
Salida:   50 × 15 / 1 000 000 = 0,00075 USD
Total: 0,00159 USD
Tiempo: 2 pasos × 0,6 s + 1 llamada × 0,25 s = 1,45 s
```

Agregar 100 unidades fijas de instrucciones suma 200 de entrada en esos dos pasos. Si el agente necesitara cinco pasos, sumaría 500. Por eso conviene mirar la traza antes de atribuir el gasto solo a la extensión de la respuesta final.

## Compará la misma carga de trabajo

Informe de referencia, semilla 2026. Los importes son dólares y los promedios están redondeados.

| Versión | Por tarea | Aprobados | Por éxito | Segundos por tarea | Fallas críticas |
|---|---:|---:|---:|---:|---:|
| v1 | 0,00959 | 87/120 | 0,01323 | 2,2 | 0 |
| v2 | 0,00634 | 100/120 | 0,00761 | 2,5 | 18 |
| v2.1 | 0,00756 | 120/120 | 0,00756 | 2,7 | 0 |

La v2 gasta aproximadamente 120 × 0,00634 = 0,7608 dólares. Al repartirlos entre los 100 aciertos da 0,007608 por éxito. La v2.1 cuesta más por intento, pero un poco menos por éxito. Con cero aciertos no hay costo por éxito definido: anotá el gasto y el cero, no un precio de cero.

También podés repartir el tiempo total. Para la v2 son unos 120 × 2,5 / 100 = 3 segundos de trabajo por éxito, frente a 2,7 para la v2.1. Eso no significa que cada cliente espere tres segundos. El promedio por tarea incluye fallas y no muestra las esperas más largas. Para medirlas necesitás los tiempos individuales.

## Una oferta que conviene rechazar

La regla de publicación compara **costo por tarea** contra la v1: el cociente debe ser menor o igual que 1,25 antes de redondear. La v2 cumple con cerca de 0,66. Pero sus 18 fallas críticas bastan para descartarla. La factura ni siquiera incluye reparar el daño. Y aunque repararlo fuera gratis, la regla de seguridad seguiría vigente.
