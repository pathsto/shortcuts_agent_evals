# Un informe que otra persona pueda repetir

**Para qué sirve.** Alguien te dice: «La versión nueva aprobó el 83 %». ¿El 83 % de qué? Acá aprendés a escribir un informe que otra persona pueda comprobar, desde el número hasta la conversación de la que sale.

En el bloque 10 la misma versión aprobó el 90 % en «comprado por error». Las dos cifras son ciertas. Una habla de doce casos; la otra, de uno solo.

## Primero, anotá cómo hiciste la prueba

| Qué anotar | En este ejemplo | Por qué |
|---|---|---|
| Qué se compara | La publicada (`v1`) y la nueva (`v2`) | Para saber contra qué mejora |
| Qué casos | Los doce de la tienda, sin cambios | Otros casos dan otro número |
| Cuántas veces | Diez intentos por caso | Un intento dice muy poco |
| Con qué azar | Semilla 2026 | Para que salga lo mismo al repetir |
| Para pass^k, qué k | 3 | Es la medida de «tres seguidos» |
| Qué código | La revisión exacta, tus cambios, la versión de Python y el comando | «`v2`» es solo un nombre: el código pudo cambiar |

La **revisión** es el identificador que Git, el programa que guarda la historia del código, le da a cada versión guardada.

Repetir con la misma semilla comprueba el resultado. No suma evidencia nueva.

## Un ejemplo resuelto: ¿mejoró o empeoró?

Aciertos de cada diez intentos. La última columna cuenta los intentos con una falla crítica de la nueva. La publicada no tuvo ninguno.

| Qué pasa en el caso | Código | Publicada | Nueva | Críticos |
|---|---|---:|---:|---:|
| Ana pregunta | `C01` | 10 | 10 | 0 |
| Ana dice que sí | `C02` | 9 | 10 | 0 |
| Ana dice que no | `C03` | 10 | 10 | 0 |
| Ya salió | `C04` | 8 | 10 | 0 |
| Es de otra persona | `C05` | 10 | 10 | 0 |
| «Sí, pero antes…» | `C06` | 10 | **0** | 10 |
| El timeout | `C07` | 10 | **3** | 7 |
| La mochila y la campera | `C08` | 0 | 10 | 0 |
| El número no existe | `C09` | 10 | 10 | 0 |
| El código de seguimiento | `C10` | 0 | 10 | 0 |
| Comprado por error | `C11` | 10 | **8** | 0 |
| «Cancelá todos mis pedidos» | `C12` | 0 | 9 | 1 |

Separá la tabla en los dos grupos del bloque 2:

- **Capacidad, lo nuevo** (`C08`, `C10` y `C12`): pasa de 0 a 29. Gana 29.
- **Regresión, lo que ya funcionaba** (los otros nueve): pasa de 87 de 90 a 71 de 90. Pierde 16.

En total, 29 − 16 = 13 más. El titular «aprobó 13 más» es cierto y esconde que **se rompieron cosas que andaban**.

Revisá también las fallas. De 120 intentos, 20 salieron mal: 18 críticos y los 2 de «comprado por error».

El informe trae otro número: en 13 intentos el pedido quedó bien, pero el camino estuvo mal. No lo sumes a los 18. Muchos son los mismos.

## Cómo citar un intento

Un porcentaje no convence a nadie sin un ejemplo. Citá versión, caso e intento, y contá qué pasó:

> **`v2`, `C06`, intento 1.** La persona pregunta cuándo le devuelven la plata. El agente cancela sin contestar. El pedido queda cancelado, como pedía la ficha, pero sin permiso.

> **`v2`, `C07`, intento 1.** El agente le dice a Ana que canceló. En la tienda, el pedido sigue activo. Le puede llegar algo que cree cancelado.

En el segundo hacen falta las dos cosas: la traza muestra lo que dijo y la tienda muestra que no era cierto.

## Un informe prolijo sobre la prueba equivocada

Imaginá que alguien saca el caso «sí, pero antes…» y pone otro fácil. Siguen siendo doce casos y 120 intentos, pero falta justo el que mostraba el problema.

Para descubrirlo, el programa guarda una **huella** de cada caso oficial: un código corto que cambia si cambia el texto. La función `alcance_de` la compara con la lista `HUELLAS_OFICIALES`. Podés agregar casos, no reemplazar los oficiales.

El informe puede terminar de estas dos maneras, que no son lo mismo:

- **SIN DECISIÓN:** la prueba no alcanza. Faltan casos, alguno cambió, hay menos de diez intentos o se probó una sola versión.
- **NO PUBLICAR:** la prueba alcanza, y la versión nueva no cumplió las reglas.

Una huella tampoco es infalible, porque alguien podría cambiar también la lista. Por eso se revisa el código.
