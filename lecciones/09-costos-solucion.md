# Con guía: qué pregunta contesta cada límite

**Los pasos.** Son tres pasos más: 1200 × 3 = 3600 tokens. Cuestan 3600 × 3 / 1 000 000 = **0,0108 dólares** más en ese intento.

**El límite.**

1. 0,01460 / 0,00959 ≈ **1,52**. No cumple 1,25.
2. Con 1,55 sí cumpliría.
3. Como aprueban todos los intentos, cada éxito cuesta lo mismo que cada tarea: 0,01460. Entonces 0,01460 / 0,01323 ≈ **1,10**, y cumpliría.

Las reglas controlan cosas distintas. Una, lo que gastás por cada pedido que llega. La otra, lo que gastás por cada pedido resuelto. Elegí cuál usar antes de ver los resultados.

## Ordenar devoluciones

| Versión | USD por tarea | USD por éxito | s por tarea | s por éxito |
|---|---:|---:|---:|---:|
| A | 0,08 | 0,1333 | 1,80 | 3,00 |
| B | 0,10 | 0,1111 | 2,25 | 2,50 |

Para B, 20 y 450 se dividen por 200 en las columnas «por tarea» y por 180 en las «por éxito».

**Recomiendo B.** Su costo por tarea es 0,10 / 0,08 = 1,25 veces el de A: justo en el límite, y vale. Usa 2,50 segundos por éxito, menos que 2,6. A usa 3,00 y se pasa.

**No prometería lo del 95 %.** Con el mismo total de 450 segundos pueden pasar cosas muy distintas:

- 180 solicitudes de 2 segundos y 20 de 4,5: solo el 90 % termina a tiempo.
- 200 solicitudes de 2,25 segundos: terminan todas.

Hace falta contar los tiempos uno por uno.

# Otra práctica: solución de las fotos antiguas

## 1. Los dos costos

El costo **por tarea** divide todo el gasto por todos los intentos:

```text
160 USD / 80 tareas intentadas = 2,00 USD por tarea intentada
```

```text
240 USD / 80 tareas intentadas = 3,00 USD por tarea intentada
```

El costo **por éxito** divide ese mismo gasto por los que salieron bien:

```text
160 USD / 40 éxitos = 4,00 USD por éxito
```

```text
240 USD / 64 éxitos = 3,75 USD por éxito
```

No se sabe cuántas fotos distintas quedaron catalogadas. Por eso esto es el costo por intento que salió bien, no por foto.

## 2. Por qué cambia el orden

Por tarea, A es más barata: 2,00 contra 3,00. Por éxito, B es más barata: 3,75 contra 4,00. A acierta la mitad de las veces y B, ocho de cada diez:

```text
Tasa de éxito de A = 40 / 80 = 0,50 = 50 %
Tasa de éxito de B = 64 / 80 = 0,80 = 80 %
```

También podés comprobarlo con `costo por tarea / tasa de éxito`:

```text
A: 2,00 USD por tarea / 0,50 = 4,00 USD por éxito
B: 3,00 USD por tarea / 0,80 = 3,75 USD por éxito
```

B gasta 1,5 veces lo que gasta A (240 / 160), pero tiene 1,6 veces los éxitos de A (64 / 40). La factura se reparte entre más éxitos.

## 3. Las revisiones y la recomendación

Primero, cuántos intentos salieron mal:

```text
A: 80 tareas intentadas − 40 éxitos = 40 tareas fallidas
B: 80 tareas intentadas − 64 éxitos = 16 tareas fallidas
```

Después, lo que cuesta revisarlos:

```text
A: 40 tareas fallidas × 5 USD por tarea fallida = 200 USD
B: 16 tareas fallidas × 5 USD por tarea fallida = 80 USD
```

Y el total:

```text
A: 160 USD del agente + 200 USD de revisión = 360 USD
B: 240 USD del agente +  80 USD de revisión = 320 USD
```

**Recomiendo B.** A se pasa del presupuesto (360 es más que 330) y B entra (320). Como entra una sola, no hace falta desempatar por precio.

Si querés comprobarlo de otra forma, este es el costo por éxito con las revisiones adentro:

```text
A: 360 USD / 40 éxitos = 9,00 USD por éxito
B: 320 USD / 64 éxitos = 5,00 USD por éxito
```

## 4. Un dato que cambiaría la decisión

Por ejemplo, cuánto cuesta revisar un error. Si costara **2 USD** en vez de 5:

```text
A: 160 USD + 40 × 2 USD = 240 USD
B: 240 USD + 16 × 2 USD = 272 USD
```

Entrarían las dos y A sería más barata: 240 contra 272. Recomendaría A, aunque B siga siendo más barata por éxito.

¿Desde qué precio conviene cada una? Si `r` es lo que cuesta cada revisión, A gasta menos cuando:

```text
160 + 40r < 240 + 16r
24r < 80
r < 10/3 USD ≈ 3,33 USD
```

Con 10/3 empatan. El presupuesto se revisa aparte: si la revisión fuera muy cara, podría no entrar ninguna.

## 5. Si no hubiera éxitos

Escribiría el gasto, los intentos, «0 éxitos» y **«costo por éxito: no definido»**. Decir «0 USD por éxito» parecería que resolver sale gratis.

## Si llegaste a otra respuesta

- **«A, porque 2,00 es menos que 3,00».** Eso dice cuánto cuesta intentar. Faltan los 40 y 16 errores, y los 5 USD de cada revisión.
- **«B, porque 3,75 es menos que 4,00».** Acertaste la versión, pero ese motivo no alcanza: no incluye las revisiones. Con revisiones de 2 USD, B sigue ganando por éxito y conviene A.
- **«Le resté a la factura lo que se gastó en los errores».** Los errores también se pagan. La factura es la misma en las dos cuentas; cambia el divisor.
- **«Cobré una revisión por foto».** Se paga una por cada intento que salió mal, aunque después esa foto salga bien.

## Tabla para revisar tu respuesta

| Qué mirar | Logrado | En parte | Todavía no |
|---|---|---|---|
| Costo por tarea | A = 2,00 y B = 3,00 USD, con toda la factura y 80 intentos | Una versión bien, o falta decir la unidad | Dividiste por los éxitos o sacaste los errores de la factura |
| Costo por éxito | A = 4,00 y B = 3,75 USD, con toda la factura y 40 y 64 éxitos | Un valor bien, o un error al copiar | Dividiste solo el gasto de los éxitos, o dividiste por 80 |
| Por qué cambia el orden | Los dos órdenes, explicados con 50 % y 80 %, o con 1,5 veces el gasto y 1,6 veces los éxitos | Los dos órdenes, sin explicar por qué | Falta un orden, o solo repetís qué número es menor |
| Decisión | 40 y 16 errores, 200 y 80 USD de revisión, 360 y 320 USD en total; B, porque entra en 330 | B, con algunas de esas cuentas | Decidiste por un solo cociente o cobraste una revisión por foto |
| Un dato que cambia la decisión | Cualquier cambio que muestre con una cuenta que la recomendación es otra, revisando el presupuesto de las dos. También vale que no entre ninguna | Nombrás el dato, pero la cuenta está incompleta | Decís que podría cambiar, sin decir qué |
| Cero éxitos | «No definido», y se conservan el gasto y los intentos | Decís que no se puede dividir, pero no cómo informarlo | Ponés 0 USD por éxito o borrás el gasto |
