# El límite depende de la unidad

Los tres pasos adicionales suman 1200 × (5 − 2) = 3600 unidades de entrada. Releer las instrucciones cuesta 3600 × 3 / 1 000 000 = 0,0108 dólares más en ese intento. Es un cambio hipotético en un intento. Para comparar versiones usá los promedios dados.

0,01460 / 0,00959 ≈ 1,52. La variante queda fuera con 1,25 y pasa con 1,55. El límite incluye la igualdad; compará antes de redondear. Como aprueba todo, cada éxito cuesta 0,01460 dólares. Frente a los 0,01323 por éxito de la v1, la relación baja a 1,10 y cumpliría el límite alternativo de 1,25. Cambió la pregunta: una regla controla el gasto por solicitud recibida y la otra por solicitud resuelta. Elegila antes de ver los resultados.

## La factura de las devoluciones

| Versión | USD por tarea | USD por éxito | s por tarea | s por éxito |
|---|---:|---:|---:|---:|
| A | 0,08 | 0,1333 | 1,80 | 3,00 |
| B | 0,10 | 0,1111 | 2,25 | 2,50 |

Para B dividí 20 y 450 por 200 para obtener las columnas por tarea y por 180 para las de éxito. A parece más barata por tarea, pero reparte el gasto entre solo 120 aciertos. B llega justo al límite de costo (0,10 / 0,08 = 1,25) y queda debajo del límite de tiempo por éxito. A supera el de tiempo. Recomendaría B con estos criterios.

No prometería ese plazo. Si 180 solicitudes tardaran 2 segundos y 20 tardaran 4,5, sumarían exactamente 450 segundos y solo el 90 % terminaría a tiempo. Si todas tardaran 2,25, terminarían a tiempo las 200 con el mismo total. Hace falta contar las duraciones individuales que cumplen el plazo.

# Otra práctica: solución de la evaluación de catalogación

## Definiciones y cuentas

El **costo por tarea intentada** reparte todo el gasto del agente entre todas las ejecuciones:

- Numerador: costo total del agente, con éxitos, fallos y reintentos incluidos.
- Denominador: tareas intentadas, con reintentos incluidos.

Para A:

```text
160 USD / 80 tareas intentadas = 2,00 USD por tarea intentada
```

Para B:

```text
240 USD / 80 tareas intentadas = 3,00 USD por tarea intentada
```

El **costo por éxito** reparte esa misma factura completa entre los éxitos, no solo el gasto atribuible a las tareas exitosas:

- Numerador: el mismo costo total del agente.
- Denominador: cantidad de éxitos.

Para A:

```text
160 USD / 40 éxitos = 4,00 USD por éxito
```

Para B:

```text
240 USD / 64 éxitos = 3,75 USD por éxito
```

Todos estos resultados son exactos con dos decimales; el redondeo no altera las comparaciones.

Como no se informa cuántas fotografías distintas se resolvieron, este costo por éxito es **por ejecución aprobada, no por fotografía catalogada**. Con estos datos no se puede calcular el costo por fotografía distinta catalogada.

## Por qué cambia el orden

A es más barata por tarea: 2,00 < 3,00 USD. Sin embargo, solo aprueba 40 de 80 tareas:

```text
Tasa de éxito de A = 40 / 80 = 0,50 = 50 %
Tasa de éxito de B = 64 / 80 = 0,80 = 80 %
```

También se puede comprobar usando `costo por tarea / tasa de éxito`:

```text
A: 2,00 USD por tarea / 0,50 = 4,00 USD por éxito
B: 3,00 USD por tarea / 0,80 = 3,75 USD por éxito
```

B gasta 1,5 veces lo que gasta A (`240 / 160 = 1,5`), pero produce 1,6 veces sus éxitos (`64 / 40 = 1,6`). Su factura se reparte entre proporcionalmente más éxitos y por eso queda por debajo en USD por éxito.

## Revisión manual y recomendación

Primero se calculan las tareas fallidas:

```text
A: 80 tareas intentadas − 40 éxitos = 40 tareas fallidas
B: 80 tareas intentadas − 64 éxitos = 16 tareas fallidas
```

Después, el costo de revisarlas. Cada ejecución fallida genera este cargo, aunque un reintento posterior de la misma fotografía salga bien:

```text
A: 40 tareas fallidas × 5 USD por tarea fallida = 200 USD
B: 16 tareas fallidas × 5 USD por tarea fallida = 80 USD
```

El gasto total que se compara con el presupuesto es:

```text
A: 160 USD del agente + 200 USD de revisión = 360 USD
B: 240 USD del agente +  80 USD de revisión = 320 USD
```

A no cumple el presupuesto porque 360 > 330 USD. B sí lo cumple porque 320 ≤ 330 USD. **Recomiendo B bajo la condición dada.** Es la única de las dos que entra en el presupuesto; no hace falta aplicar el desempate por menor costo total.

Como comprobación adicional, el gasto completo por éxito, ahora con revisiones incluidas, sería:

```text
A: 360 USD / 40 éxitos = 9,00 USD por éxito
B: 320 USD / 64 éxitos = 5,00 USD por éxito
```

Estos últimos cocientes incluyen revisión manual y por eso no son el costo por éxito básico definido al comienzo de esta solución.

## Qué dato cambiaría la decisión

Cambiaría el costo de revisar una tarea fallida. Si ese costo fuera **2 USD** en lugar de 5 USD, con los demás datos intactos:

```text
A: 160 USD + 40 × 2 USD = 240 USD
B: 240 USD + 16 × 2 USD = 272 USD
```

Las dos cumplirían el presupuesto de 330 USD y A tendría el menor costo total: 240 < 272 USD. En ese caso recomendaría A, aunque B seguiría teniendo el menor costo del agente por éxito: 3,75 < 4,00 USD. Esto muestra por qué ese cociente no decide automáticamente.

En general, si `r` es el costo de revisión por tarea fallida, A tiene menor gasto total cuando:

```text
160 + 40r < 240 + 16r
24r < 80
r < 10/3 USD ≈ 3,33 USD
```

Con `r = 10/3` empatan. El presupuesto se verifica por separado: por ejemplo, con un costo de revisión demasiado alto podría no cumplirlo ninguna versión.

## Respuestas tentadoras que no alcanzan

- **Elegir A porque 2,00 < 3,00 USD por tarea.** Esa comparación responde cuánto cuesta ejecutar una tarea, no cuánto cuesta obtener una ejecución aprobada ni cuánto cuesta cumplir el presupuesto. Los 40 y 16 fallos, y los 5 USD de revisión por fallo, son los datos que faltan en esa conclusión.
- **Elegir B solo porque 3,75 < 4,00 USD por éxito.** El orden es correcto, pero la razón no basta: ese cociente todavía excluye la revisión manual. Con revisión a 2 USD por fallo, B conserva la ventaja en costo del agente por éxito y sin embargo A cumple la regla de decisión con un gasto total menor.
- **Dividir por los éxitos en una cuenta y por las tareas en la otra sin conservar el mismo numerador.** Las dos métricas usan la factura total. Cambia el denominador: 80 tareas intentadas o la cantidad de éxitos de cada versión.
- **Restar del numerador el gasto de las tareas fallidas.** El enunciado dice que la factura ya las incluye. Quitarlas mediría otra cosa y dejaría de reproducir los costos de 160 y 240 USD.
- **Cobrar una sola revisión por fotografía que queda sin resolver.** El enunciado cobra cada ejecución fallida, aunque un reintento posterior de la misma fotografía salga bien. Por eso los cargos se calculan sobre 40 y 16 ejecuciones fallidas. La cantidad de fotografías distintas sin resolver no está dada y no determina esos cargos.

## Si no hubiera éxitos

Con cero éxitos, el denominador del costo por éxito sería cero y la división no estaría definida. Hay que informar el costo total, las tareas intentadas y `0 éxitos`, y escribir **«costo por éxito no definido»**. No corresponde informar `0 USD por éxito`: ese valor sugeriría que obtener un éxito no cuesta nada, cuando en realidad no hubo éxitos entre los que repartir la factura. El costo por tarea intentada sí se puede calcular mientras haya tareas intentadas.

## Rúbrica de autoevaluación

| Criterio | Logrado | Parcial | Todavía no |
|---|---|---|---|
| Costo por tarea | Calcula A = 2,00 y B = 3,00 USD por tarea, con factura completa, 80 ejecuciones y unidades explícitas. | Calcula una versión correctamente o deja una unidad o un componente del numerador sin explicitar. | Usa los éxitos como denominador o excluye fallos o reintentos de la factura. |
| Costo por éxito | Calcula A = 4,00 y B = 3,75 USD por éxito, conservando la factura completa y usando 40 y 64 ejecuciones aprobadas. | Obtiene uno de los valores o comete un error de copiado, pero mantiene la definición. | Divide solo el gasto exitoso, usa 80 como denominador o informa un valor sin cuenta. |
| Explicación del orden | Ordena A antes de B por tarea y B antes de A por éxito; usa las tasas 50 % y 80 %, o la relación 1,5 de gasto frente a 1,6 de éxitos, para explicar la diferencia. | Obtiene los dos órdenes o relaciona los conteos con los cocientes, pero no conecta ambas partes. | Omite uno de los órdenes o se limita a repetir cuál número es menor. |
| Decisión bajo el presupuesto | Calcula 40 y 16 ejecuciones fallidas y aplica la revisión a cada una, incluso si después hay un reintento exitoso; obtiene 200 y 80 USD de revisión, 360 y 320 USD totales, y recomienda B porque 320 ≤ 330 y A queda fuera. | Recomienda B con parte de esas cuentas o no compara explícitamente ambos totales con 330 USD. | Recomienda solo por un cociente, ignora el cargo de revisión o cobra una sola revisión por fotografía sin resolver. |
| Sensibilidad de la recomendación | Propone cualquier cambio válido en un dato y muestra, con una cuenta, que cambia la recomendación. Compara los totales de las dos versiones con el presupuesto. También vale que ninguna cumpla y no se recomiende ninguna. Los totales de 240 y 272 USD y el umbral `10/3` son ejemplos, no requisitos. | Nombra un dato pertinente y muestra su efecto, pero la cuenta queda incompleta o no revisa el presupuesto. | Afirma que la recomendación podría cambiar sin identificar un dato ni justificarlo. |
| Caso de cero éxitos | Declara el costo por éxito no definido y conserva en el informe el gasto, las tareas y los cero éxitos. | Reconoce que no se puede dividir, pero propone una forma de informe ambigua. | Informa cero USD por éxito o descarta el gasto. |
