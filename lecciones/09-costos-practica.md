# Con guía: mové el límite en papel

Una variante de la v2.1 lee 1200 unidades de instrucciones en cada paso. Cada millón de unidades de entrada cuesta 3 dólares. Si un intento pasa de dos pasos a cinco, ¿cuánto aumenta el gasto solo por releer esas instrucciones?

La variante aprueba los 120 intentos y cumple las demás reglas. Cuesta 0,01460 dólares por tarea. La v1 cuesta 0,00959 por tarea y 0,01323 por éxito. Dividí el costo por tarea de la variante por el de la v1. ¿Cumple el tope oficial de 1,25? ¿Y uno hipotético de 1,55? Se acepta la igualdad y se compara antes de redondear. Los precios impresos están redondeados, pero alcanzan para distinguir estos dos límites. Por último, probá en papel un tope de 1,25 sobre el costo por éxito.

## Sin ayuda: clasificación de devoluciones

Dos versiones ficticias procesan las mismas 200 solicitudes. A, la actual, gasta 16 dólares, aprueba 120 y consume 360 segundos en total. B gasta 20 dólares, aprueba 180 y consume 450 segundos. Ninguna tiene fallas críticas. El presupuesto admite hasta 1,25 veces el gasto por tarea de A y exige como máximo 2,6 segundos de trabajo por éxito.

Prepará una tabla con costos y tiempos por tarea y por éxito. Recomendá una versión según esos dos límites. ¿Podés prometer que el 95 % de las solicitudes terminará en 2,6 segundos o menos? Defendé tu respuesta.

# Otra práctica: evaluación de un agente de catalogación

Una cooperativa de bibliotecas evalúa dos versiones de un agente que cataloga fotografías históricas. Una tarea es una ejecución sobre una fotografía. La tarea es un éxito si esa ejecución produce una ficha que pasa la validación de fecha, autoría y ubicación.

Todos los datos son inventados. Las versiones A y B de esta práctica no son las de la clasificación de devoluciones. Las soluciones de las dos prácticas se abren juntas; la de esta va al final.

## Datos de la corrida

Las dos versiones recibieron las mismas fotografías. Las cifras incluyen todos los reintentos: cada reintento suma una tarea intentada y su gasto ya está dentro del costo total. Por eso, 80 cuenta ejecuciones, no fotografías distintas. El costo total incluye tanto las ejecuciones exitosas como las fallidas.

| Versión | Tareas intentadas | Éxitos | Costo total del agente (USD) |
|---|---:|---:|---:|
| A | 80 | 40 | 160 |
| B | 80 | 64 | 240 |

Cada ejecución fallida requiere una revisión manual que cuesta **5 USD**, aunque un reintento posterior de la misma fotografía salga bien. Ese cargo no está incluido en el costo total del agente de la tabla.

Para el lote de 80 tareas intentadas de cada versión, con estas mismas cifras, el presupuesto admite un gasto total de hasta **330 USD**, sumando el agente y las revisiones manuales. Entre las versiones que cumplen el presupuesto, la cooperativa elige la de menor costo total.

## Consignas

1. Calculá el costo por tarea intentada y el costo por éxito de cada versión. Escribí el numerador, el denominador y las unidades de cada cuenta.
2. Ordená las versiones de menor a mayor según cada costo. Compará los dos órdenes y explicá cómo se relacionan con los conteos o las tasas de éxito.
3. Calculá el gasto total de cada versión, incluidas las revisiones manuales, y recomendá una versión bajo la condición de presupuesto dada. Fundamentá la recomendación con las cuentas.
4. Indicá un dato concreto que cambiaría tu recomendación y mostrá con una cuenta cómo cambiaría.
5. Explicá cómo informarías el costo por éxito si una versión tuviera cero éxitos.

Expresá los costos unitarios (por tarea o por éxito) en USD con dos decimales; los totales pueden ir en USD enteros cuando son exactos. Conservá los valores exactos durante las cuentas y redondeá solo el resultado final; si necesitás un valor intermedio aproximado, usá al menos cuatro decimales.
