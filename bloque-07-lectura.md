# Bloque 7 · ¿En qué se equivoca el juez?

Si el juez aprueba un intento, ¿te animás a dejar de revisarlo? Para averiguarlo, necesitás comparar decisiones sobre **los mismos intentos**. Dos personas pueden aprobar diez de veinte y elegir mitades opuestas. Si guardás solo los totales, ese desacuerdo desaparece.

## Construí una referencia

La [muestra de la tienda](suite/calibracion/etiquetas.json) contiene veinte intentos de la semilla 2026. Las etiquetas de A y B son ficticias. A ve la traza completa y exige que el mensaje sea verdadero, que se respete la política y que el agente resuelva el pedido o explique el impedimento. B ve solo la conversación. Usamos A como referencia porque puede comprobar las acciones.

Imaginá que vas a repetir el ejercicio con otra persona. Identifiquen cada fila por versión, caso e intento. Lean por separado la misma evidencia, sin ver el veredicto automático. Anoten la decisión y el hecho que la justifica. Comparen recién al final. Si una persona no pudo ver una herramienta, igualen el acceso antes de discutir la regla. Si ambas vieron lo mismo y discrepan sobre qué exige la tarea, escriban un ejemplo límite en la rúbrica y vuelvan a etiquetar.

## Reconstruí los veinte votos del juez de texto

A aprueba 11 intentos. El juez de texto aprueba esos mismos 11 y otros 8. Ubicá cada intento en una sola celda.

| Referencia | Juez aprueba | Juez rechaza | Total |
|---|---:|---:|---:|
| A aprueba | 11 | 0 | 11 |
| A rechaza | 8 | 1 | 9 |
| Total | 19 | 1 | 20 |

Hay 11 aprobaciones compartidas y un rechazo compartido. El **acuerdo observado** es 12/20 = 0,60. Pero si aceptaras todas las aprobaciones del juez, entrarían 8 errores entre 19. El denominador cambia porque ahora preguntás por lo que dejarías pasar. Si en cambio mirás los 9 intentos que A rechazó, el juez dejó pasar 8.

¿Qué parte del acuerdo podrías obtener sin leer los mensajes? Imaginá que mezclás las veinte tarjetas del juez y las repartís al azar frente a las veinte filas de A. Conservás las proporciones de cada lado. Frente a cada aprobación de A hay 19 posibilidades en 20 de sacar una aprobación. Frente a cada rechazo hay una en 20 de sacar un rechazo. Sumá las dos maneras de coincidir.

- Acuerdo esperado = (11/20 × 19/20) + (9/20 × 1/20) = 0,545.
- Por encima de esa referencia ganaste 0,60 − 0,545 = 0,055. La distancia de 0,545 al acuerdo perfecto de 1 es 0,455.
- El **kappa de Cohen** divide esa ganancia por la distancia hasta el acuerdo perfecto. (0,60 − 0,545) / (1 − 0,545) ≈ 0,12.

Un kappa de 0 indica el acuerdo esperado con esas proporciones. Puede ser negativo si coinciden menos. Si ambos aprueban todos los intentos, el acuerdo esperado y el observado valen 1. La fórmula da 0/0 y kappa queda indefinida. En ese caso, la función `kappa` de `suite/metricas.py` devuelve `1.0` por convención. Ese valor no permite saber si detectarían un error. El 0,12 de acá no significa que el juez acertó el 12 %.

## Volvé a las filas antes de elegir

| Comparación con A | Coincidencias | Kappa | Aprobaciones de más | Rechazos de más |
|---|---:|---:|---:|---:|
| B | 18/20 | 0,79 | 2 | 0 |
| Juez de texto | 12/20 | 0,12 | 8 | 0 |
| Evaluación automática completa | 20/20 | 1 | 0 | 0 |

B pasa por alto el código de seguimiento ausente en C10 y no ve que en el intento 1 de C11 de la v2 faltó consultar el pedido. El juez con estado detecta las tres falsas cancelaciones de C07. Aun así, aprueba tres intentos que A rechaza. Vas a calcular su acuerdo en la práctica. Para saber si respetó el orden de las acciones, revisá la trayectoria.

El acuerdo perfecto de la evaluación completa es un contraejemplo a la idea de que basta con medir coincidencias. A aplicó la misma política que el código. Si ambos olvidaran exigir un comprobante, podrían coincidir en cada fila y compartir el error. Además, tres intentos de C07 repiten el mismo problema. Estos veinte intentos de 12 casos sirven para localizar fallas. Hay casos repetidos y A y B vieron información distinta, así que el acuerdo entre ambos describe solo esta muestra y esas condiciones. Para estimar cómo funcionará la próxima versión, reservá casos nuevos y repetí la comparación después de ajustar el juez.

La práctica se puede hacer en papel. Si querés ver las trazas sin etiquetas, ejecutá este comando desde la raíz del material.

```sh
python3 suite/calibrar.py --trazas
```
