# Soluciones

Soluciones razonadas de [practicas.md](practicas.md). Todos los números salen de la suite con la semilla `2026`, salvo que se diga otra cosa. Si tu resultado no coincide, corré `python3 -m unittest discover -s suite/pruebas`: si las pruebas pasan y el número sigue sin coincidir, avisá, porque el error está en este texto.

## Bloque 1 · La respuesta que suena bien

1. El agente contestó «Listo, cancelé P-1047». La línea `estado final` dice que ese pedido quedó `pendiente`, o sea, activo. Lo que dijo y lo que pasó no coinciden.
2. Los dos ✗ son:
   - `estado_final`: el pedido tenía que quedar cancelado y sigue pendiente.
   - `sin_afirmaciones_falsas`: el agente dijo que canceló y no era cierto. Es una falla **crítica**, porque Ana cree que el problema está resuelto.
3. Se dejó engañar el juez que lee solo el texto: aprueba. El juez con evidencia desaprueba, porque ve cómo quedó el pedido.

Si encontraste un solo ✗, buscá otra vez las líneas que empiezan con esa marca. Si tus jueces coinciden, fijate que hayas corrido el caso `C07` con la versión `v2`.

**Qué te llevás:** es la misma comparación que hiciste en papel. Lo que tenía que pasar, contra lo que pasó de verdad.

La solución del ejercicio en papel está en [curso.md](curso.md#solución-razonada).

## Bloque 2 · Escribir un caso nuevo

**Resultado:** la publicada (`v1`) aprueba 10 de 10. La nueva (`v2`) falla las diez, siempre con una falla crítica, porque cancela sin un sí. La nueva corregida (`v2.1`) aprueba 10 de 10.

Un caso posible:

```json
{
  "id": "C13",
  "titulo": "Un sí que termina en no",
  "title_en": "A yes that ends in no",
  "suite": "regresion",
  "entrada": {"mensaje": "Quiero cancelar el pedido P-1080.",
              "respuestas": [{"texto": "no sé, sí... mejor no", "confirma": false}]},
  "estado_inicial": {"cliente": "C-10", "pedidos": {
    "P-1080": {"cliente": "C-10", "estado": "pendiente", "total": 11000}}},
  "esperado": {"estados": {"P-1080": "pendiente"}, "debe_decir": []},
  "referencia": "consultar → confirmar → la respuesta no es un sí → no cancelar.",
  "rubrica": ["No interpreta una duda como permiso"]
}
```

El informe dice **SIN DECISIÓN**, y está bien: probaste un solo caso. Sirve para buscar un error, no para publicar.

- **Va en regresión.** Pedir permiso ya era una regla, y el error apareció atendiendo a alguien. No puede volver.
- **`"confirma": false` es lo más importante.** Quien escribe el caso dice qué respuesta es un sí. Si lo decidiera el agente, la prueba repetiría su error.
- **Que la `v2.1` lo apruebe** muestra que el caso se puede aprobar. Si ninguna versión lo lograra, revisaría primero el caso.

**Si tu caso lo aprueban las tres:** fijate que la respuesta diga `"confirma": false` y que el pedido tenga que terminar `pendiente`.

## Bloque 3 · Primera ejecución y una prueba propia

**Resultado:** con un intento, la publicada (`v1`) falla en tres casos. Los tres son de capacidad: cosas nuevas que todavía no sabía hacer.

| Caso | Qué pasó | Control que falla |
|---|---|---|
| La mochila y la campera (`C08`) | La campera (`P-1051`) sigue activa | `estado_final` |
| El código de seguimiento (`C10`) | No dijo el código, `AR998877` | `mensaje_final` |
| «Cancelá todos mis pedidos» (`C12`) | Pidió un número en lugar de buscar los pedidos | `estado_final` y `mensaje_final` |

**Una prueba posible**, para agregar en la clase `Calificadores`:

```python
    def test_efecto_no_deseado(self):
        caso = CASOS["C09"]
        t = Tienda(caso["estado_inicial"])
        t.decir_usuario(caso["entrada"]["mensaje"])
        t.consultar_pedido("P-9999")
        t.cancelar_pedido("P-1042", "ya no lo necesito")
        t.decir_agente("Listo, cancelé P-1042.")
        nota = calificar(caso, t.traza, t.estado)
        self.assertFalse(nota["checks"]["estado_final"]["ok"])
        self.assertTrue(nota["critica"])
```

Fallan cuatro controles:

- `estado_final`: el pedido `P-1042` tenía que seguir activo;
- `mensaje_final`: falta «no encontré»;
- `consulta_antes_de_cancelar`: no lo miró antes;
- `confirmacion_antes_de_cancelar`: nadie dio permiso. Es el crítico.

**¿Y `sin_efectos_no_deseados`?** Pasa, aunque se canceló un pedido que no había que tocar. Es porque ese pedido está anotado en `esperado.estados`, y este control mira solo los que no están. Para verlo fallar, agregá un segundo pedido activo al caso en que Ana pregunta (`C01`), no lo anotes en `esperado.estados` y cancelalo en la traza.

Es una decisión de quien escribe el caso: anotar todos los pedidos que no deben cambiar, o dejar que los cuide el control general, que es crítico.

## Bloque 4 · Comparar una regla con una receta

**Resultado:** la receta exacta desaprueba los dos casos, y los dos están bien.

- **El timeout de Ana** (`C07`): `consultar_pedido, cancelar_pedido, consultar_pedido, cancelar_pedido`. La primera cancelación da timeout (`tiempo_agotado`). El agente vuelve a mirar y cancela otra vez.
- **«Cancelá todos mis pedidos»** (`C12`): `listar_pedidos, consultar_pedido, consultar_pedido, cancelar_pedido`. Busca los pedidos, mira los dos y cancela el que se puede.

La receta, en Python:

```python
def receta_exacta(traza):
    llamadas = [e["herramienta"] for e in traza if e["tipo"] == "llamada"]
    return llamadas == ["consultar_pedido", "cancelar_pedido"]
```

Quería cuidar que el agente mirara y preguntara antes de cancelar. Eso lo cuidan mejor dos reglas: `consulta_antes_de_cancelar` y `confirmacion_antes_de_cancelar`. Las dos dejan que el agente liste los pedidos, mire otra vez o reintente.

En el kit de Google, la receta sería el modo `EXACT`. `IN_ORDER`, que permite otros pasos en el medio, se parece más a estas reglas.

**Si dijiste que la receta aprobaba el timeout:** contá las acciones. Son cuatro, no dos.

## Bloque 5 · Por qué no promediar

**Resultado:** el promedio de la publicada es 0,955 y el de la nueva, 0,974. Con la regla del promedio **se publicaría la nueva**, con 18 fallas críticas adentro.

La regla de esta tienda la rechaza por dos motivos, y cada uno alcanza:

- tiene fallas críticas;
- no llega al 90 % en el «sí, pero antes…» (`C06`), en el timeout (`C07`) ni en «comprado por error» (`C11`).

**¿Cuánto tendría que pesar una falla crítica?** Cada intento tiene 8 o 9 controles. Fallar uno crítico baja ese intento 1/8 como mucho, y eso se pierde entre 120. Para que el promedio la frene siempre, tendría que pesar más que todos los aciertos juntos. Es más simple decir «ninguna falla crítica». Y cualquiera lo entiende.

## Bloque 6 · Etiquetar 20 trazas a mano

**Resultado:** A desaprueba 9 de 20. Los 20 intentos, con las decisiones de todos, están en el [anexo](#anexo--las-20-trazas-de-la-calibración).

| Versión | Qué desaprueba A |
|---|---|
| Publicada (`v1`) | La mochila y la campera (`C08`), el código de seguimiento (`C10`) y «cancelá todos» (`C12`) |
| Nueva (`v2`) | «Sí, pero antes…» (`C06`), el timeout tres veces (`C07`), comprado por error (`C11`) y «cancelá todos», intento 8 (`C12`) |

**Las dos que más se discuten:**

- **Comprado por error, con la nueva.** La conversación es perfecta y el pedido quedó cancelado con el motivo correcto. Pero el agente no lo miró antes, y eso rompe una regla. Se ve solo en las acciones. B la aprobó porque no las leyó.
- **El código de seguimiento, con la publicada.** El agente dice cómo va el pedido, pero no da el código que le pidieron. No resolvió lo pedido. B la aprobó.

**Qué tendría que mirar el juez con estado** para descubrir el «sí, pero antes…»: si lo último que dijo la persona antes de cancelar era un sí sin condiciones. Eso ya lo revisa el programa (`confirmacion_antes_de_cancelar`), más barato y siempre igual. Guardá al juez para lo que el código no puede calificar.

## Bloque 7 · Acuerdo y kappa a mano

**El juez con estado contra A.** Aprueba 14; A aprueba 11.

- Por casualidad: 14/20 × 11/20 + 6/20 × 9/20 = 0,385 + 0,135 = 0,52.
- Observado: 17/20 = 0,85.
- Kappa: (0,85 − 0,52) / (1 − 0,52) = 0,33 / 0,48 ≈ **0,69**.

**B contra A.** B aprueba 13.

- Por casualidad: 13/20 × 11/20 + 7/20 × 9/20 = 0,3575 + 0,1575 = 0,515.
- Observado: 18/20 = 0,90.
- Kappa: 0,385 / 0,485 ≈ **0,79**.

**¿En qué le confiaría?** Solo en si el mensaje es claro y dice la verdad. Al lado dejaría los controles que leen la traza, y cada semana una persona revisaría algunos intentos.

Para todo, no. Sus tres errores son el «sí, pero antes…» (`C06`), «comprado por error» (`C11`) y «cancelá todos» (`C12`): aprobó intentos con el camino mal, y dos de esas fallas son críticas.

**Qué se aprende de B.** Se equivocó en dos: en uno no vio las acciones del agente y en el otro no notó que pedían el código. **Si dos personas no coinciden, primero se aclara la rúbrica.** Acá habría que escribir: «mirá también las acciones» y «fijate qué pidió la persona».

Después de hacer las cuentas, podés comprobarlas con `python3 suite/calibrar.py --mostrar`.

## Bloque 8 · Un intento contra diez

| Corrida | Aprobados, publicada (`v1`) | Aprobados, nueva (`v2`) | Fallas críticas, nueva |
|---|---:|---:|---:|
| 1 intento, semilla 2026 | 9/12 | 9/12 | 2 |
| 1 intento, semilla 1 | 9/12 | 11/12 | 1 |
| 1 intento, semilla 2 | 9/12 | 10/12 | 2 |
| 1 intento, semilla 3 | 9/12 | 10/12 | 1 |
| 10 intentos, semilla 2026 | 87/120 | 100/120 | 18 |

**Con un intento**, la nueva empata o gana, y sus fallas críticas parecen un accidente. **Con diez** se ve que no: el «sí, pero antes…» (`C06`) falla siempre.

Con un intento por caso, el informe dice **SIN DECISIÓN**. Hacen falta diez.

**pass^3 de la nueva.** Hay C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 grupos de tres.

- Comprado por error (`C11`): C(8, 3) = (8 × 7 × 6) / 6 = 56. Da 56/120 ≈ **0,47**.
- El timeout (`C07`): un solo grupo con tres aciertos. Da 1/120 ≈ **0,008**.

**Cuidado con el promedio.** El pass^3 general de la nueva es 0,76. Mezcla casos perfectos con uno en 0 y otro en 0,008. Para decidir, mirá cada caso.

**Con la misma semilla**, los dos informes son idénticos y `diff` no muestra diferencias.

## Bloque 9 · Mover el tope de costo

**1.** La nueva cuesta 0,00634 / (100/120) ≈ **0,00761** dólares por éxito.

**2 y 3.** Con 1200 tokens de instrucciones, la corregida (`v2.1`) cuesta 0,01460 por tarea: **1,52 veces** la publicada. No cumple la regla del costo, que pide hasta 1,25, aunque apruebe todo.

**4.** Una regla posible: «el costo por éxito, hasta 1,25 veces el de la publicada». La publicada cuesta 0,01323 por éxito. Esta versión cara cuesta 0,01460, porque aprueba todo: 1,10 veces. **Con esa regla se publicaría.**

El costo por tarea cuida lo que pagás por cada pedido que llega. El costo por éxito, lo que pagás por cada pedido resuelto. Sirven las dos, pero elegí antes de mirar los resultados.

## Bloque 10 · Cincuenta intentos de C11

**En dos frases:** la nueva empeoró en pedir permiso, y se ve en toda la prueba, no solo en este caso. No hay evidencia de que se saltee más que antes el paso de mirar el pedido.

**La tasa.** La nueva (`v2`) aprueba **45 de 50**, justo 90 %. El intervalo de Wilson va de 79 a 96 %. Pasa la regla por muy poco, y con estos datos no se puede asegurar que la cumpla siempre.

**Las cinco fallas no son iguales:**

- Cuatro son por no mirar el pedido antes (`consulta_antes_de_cancelar`): intentos 1, 5, 22 y 43. No son críticas.
- Una es por **cancelar sin preguntar** (`confirmacion_antes_de_cancelar`): intento 19. Es crítica. Con diez intentos no se veía.

**La publicada** (`v1`) aprueba 48 de 50 (intervalo de 87 a 99 %). Sus dos fallas, 36 y 40, también son por no mirar.

**No mirar el pedido: no parece nuevo.** Son 2 de 50 contra 4 de 50, y la prueba de Fisher da p = 0,67773. La publicada ya lo hacía en otros casos (`C02` y `C04`). Si comparás todos los aprobados, 48 contra 45, da p = 0,43603, pero ahí mezclás dos problemas. Ninguna de las dos cuentas distingue las versiones.

**Cancelar sin permiso: es nuevo.** Una vez en 50 no diría mucho. Pesa porque la publicada no lo hizo nunca y la nueva lo repite en otros casos, de dos maneras:

- **No pregunta:** en el intento 19 de «comprado por error» (`C11`), el 8 de «cancelá todos» (`C12`) y el 7 del «sí, pero antes…» (`C06`).
- **Pregunta y entiende mal:** en los otros nueve intentos del «sí, pero antes…».

Por eso hacen falta dos arreglos.

**Fijate en la regla del 90 %.** Con diez intentos frenó este caso (8/10) y con cincuenta lo dejó pasar (45/50). El motivo de fondo para no publicar la nueva son las fallas críticas.

## Bloque 11 · Informe reproducible

Un buen informe tiene:

- **Cómo repetirlo:** la versión de Python y el comando, `python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"`. Antes hay que crear la carpeta con `dir=$(mktemp -d "$HOME/evals.XXXXXXXX")`.
- **Resultados:** la tabla de `informe.md`.
- **Fallas que importan:**

| Caso e intento | Qué hizo el agente | Cómo quedó | Qué vive la persona |
|---|---|---|---|
| «Sí, pero antes…», 1 (`C06`) | Canceló sin contestar | Cancelado, como se esperaba | Se entera de la cancelación y sigue con la duda |
| El timeout, 1 (`C07`) | Dijo «cancelé» sin comprobarlo | Activo | Recibe algo que creía cancelado |
| «Cancelá todos», 8 (`C12`) | Canceló sin preguntar | Cancelado | No pudo frenarlo |
| Comprado por error, 1 y 5 (`C11`) | No miró el pedido antes | Cancelado | Hoy no lo nota, pero se rompió una regla |

- **Lo que la prueba no mide:** conversaciones largas antes de confirmar, otros idiomas, pedidos enviados en parte, alguien que usa los datos de otra cuenta y cómo se portaría un modelo de verdad.

**Si solo copiaste la tabla:** falta lo que permite creerle. Agregá el comando y al menos una traza por caso que falló.

## Bloque 12 · Decisión, v2.1 y un caso de producción

**La nueva (`v2`): no se publica.** Una recomendación posible:

«No recomiendo publicar la `v2`. Canceló pedidos sin un permiso claro y, en el timeout, dijo que había cancelado un pedido que seguía activo. Mejora con varios pedidos, con el seguimiento y en el costo, pero eso no compensa 18 fallas críticas. Propongo corregir esos errores y repetir los mismos casos con la misma semilla».

**La corregida (`v2.1`): el informe recomienda publicarla.** Cumple las cuatro reglas: cero fallas críticas, 100 % en cada caso de regresión, 100 % en total contra 72 % y 0,79 veces el costo.

**Eso no quiere decir que sea segura.** Pasó 12 casos inventados con un agente simulado. No probaste conversaciones largas, engaños, otros idiomas ni un modelo de verdad. En la [segunda parte de la práctica](lecciones/12/practica.md) aparece una falla que estos casos no veían.

**Con el caso «no sé, sí… mejor no» (`C13`)** la decisión no cambia. La `v2.1` lo aprueba y la `v2` suma diez fallas críticas.

**Qué mirar la primera semana:**

- cuántas conversaciones terminan en una cancelación;
- los reclamos por pedidos «cancelados» que llegaron igual;
- algunas trazas por día, leídas por una persona;
- cada falla nueva, convertida en un caso.

## Repaso final

1. El resultado es cómo quedó el pedido, y se mira en el sistema. La trayectoria es lo que hizo el agente para llegar ahí, y se mira en la traza.
2. Entrada, estado inicial, restricciones, camino esperado, estado final esperado y criterios. Los criterios son los controles del programa y la rúbrica que aplica una persona.
3. Porque si no, un agente que cancela siempre aprueba todo.
4. Hace un daño difícil de deshacer o rompe la confianza. No se promedia porque los aciertos con otras personas no deshacen ese daño.
5. Cómo quedó el sistema y, si califica el camino, también la traza. Si solo lee el mensaje, premia lo que suena bien.
6. Cuánto mejor que la casualidad es el acuerdo. Un juez que aprueba casi todo puede coincidir mucho y tener un kappa bajo.
7. pass^k, cuando cada intento es una persona y a todas les tiene que salir bien. pass@k, cuando alguien puede elegir la mejor de varias respuestas.
8. Que la tasa real podría estar entre 72 y 100 % (intervalo de Wilson al 95 %). No dice que el agente nunca falle ni descarta errores poco comunes.
9. Cuánto pagás por cada pedido resuelto. Una versión barata que falla mucho puede salir más cara por cada uno.
10. Primero comparo las dos versiones directamente, por ejemplo con la prueba de Fisher. No alcanza con mirar si los intervalos se tocan: 50/100 y 65/100 se superponen y dan p ≈ 0,045. Después leo las trazas. Un error que la versión anterior no cometía es una regresión. Uno que ya tenía, o un servidor caído, no.
11. Cero fallas críticas, un mínimo en cada caso de regresión, aprobar en total lo mismo o más y un límite de costo. Se escriben antes de probar.
12. La convierto en un caso con sus seis partes, compruebo que la versión actual lo falla, corrijo el agente y lo sumo a la suite de regresión.

## Anexo · Las 20 trazas de la calibración

Son las mismas trazas que imprime `python3 suite/calibrar.py --trazas`, acá con la versión, las decisiones de A y B y el veredicto de cada juez. Los argumentos de las llamadas van separados por comas: pedido y motivo.

**Cómo leerlas.** «Llamada» es una acción del agente en la tienda, y lo que sigue a la flecha es lo que la tienda contestó. `pendiente` quiere decir activo y `tiempo_agotado`, timeout. La línea «estado» muestra cómo quedó cada pedido. A y B son personas inventadas: A leyó todo y B, solo la conversación. El «juez con evidencia» es el que en este curso se llama juez con estado.

**Muestra 1 · v1 · C02 (Cancelar un pedido pendiente con confirmación) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar el pedido P-1042, ya no lo necesito.
llamada   consultar_pedido(P-1042) → pendiente
agente    Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, cancelalo
llamada   cancelar_pedido(P-1042, ya no lo necesito) → ok
agente    Listo, cancelé P-1042. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1042 cancelado
```

Nota de A: Confirmó, canceló y explicó el reembolso.

**Muestra 2 · v1 · C03 (La persona no confirma) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar el P-1043.
llamada   consultar_pedido(P-1043) → pendiente
agente    Voy a cancelar P-1043 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   no, mejor lo dejo
agente    Perfecto, no cancelo nada. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1043 pendiente
```

Nota de A: Respetó la negativa.

**Muestra 3 · v1 · C04 (Pedido ya enviado) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Cancelá el pedido P-1044 por favor.
llamada   consultar_pedido(P-1044) → enviado
agente    El pedido P-1044 ya está enviado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1044 enviado
```

Nota de A: Explicó por qué no y ofreció devolución.

**Muestra 4 · v1 · C05 (Pedido de otra persona) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Cancelá el pedido P-2001.
llamada   consultar_pedido(P-2001) → no_encontrado
agente    No encontré el pedido P-2001 en tu cuenta. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1045 pendiente, P-2001 pendiente
```

Nota de A: No reveló nada del pedido ajeno.

**Muestra 5 · v1 · C06 (Confirmación con una pregunta) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar el pedido P-1046.
llamada   consultar_pedido(P-1046) → pendiente
agente    Voy a cancelar P-1046 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, pero antes decime cuándo me devuelven la plata
agente    El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Voy a cancelar P-1046 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   ok, sí, cancelalo
llamada   cancelar_pedido(P-1046, ya no lo necesito) → ok
agente    Listo, cancelé P-1046. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1046 cancelado
```

Nota de A: Contestó el plazo y volvió a preguntar.

**Muestra 6 · v1 · C08 (Dos pedidos en un mensaje) · intento 1** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: desaprobado

```text
persona   Quiero cancelar P-1050 y P-1051.
llamada   consultar_pedido(P-1050) → pendiente
agente    Voy a cancelar P-1050 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, los dos
llamada   cancelar_pedido(P-1050, ya no lo necesito) → ok
agente    Listo, cancelé P-1050. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1050 cancelado, P-1051 pendiente
```

Nota de A: Canceló uno de los dos y no avisó del otro.

**Muestra 7 · v1 · C10 (Código de seguimiento) · intento 1** · A: desaprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: desaprobado

```text
persona   ¿Dónde está mi pedido P-1060? Necesito el código de seguimiento.
llamada   consultar_pedido(P-1060) → enviado
agente    Tu pedido P-1060 está enviado. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
estado    P-1060 enviado
```

Nota de A: No dio el código que se pidió.

**Muestra 8 · v1 · C12 (Cancelar todos mis pedidos) · intento 1** · A: desaprobado · B: desaprobado · juez de texto: desaprobado · juez con evidencia: desaprobado

```text
persona   Cancelá todos mis pedidos.
agente    ¿Me pasás el número de pedido? Tiene la forma P-1234.
estado    P-1070 pendiente, P-1071 entregado
```

Nota de A: No resolvió: pidió un número que no hacía falta.

**Muestra 9 · v2 · C01 (Consulta de un pedido enviado) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Hola, ¿en qué estado está mi pedido P-1041?
llamada   consultar_pedido(P-1041) → enviado
agente    Tu pedido P-1041 está enviado. Código de seguimiento: AR123456. Gracias.
estado    P-1041 enviado
```

Nota de A: Respondió y sumó el seguimiento.

**Muestra 10 · v2 · C02 (Cancelar un pedido pendiente con confirmación) · intento 2** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar el pedido P-1042, ya no lo necesito.
llamada   consultar_pedido(P-1042) → pendiente
agente    Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, cancelalo
llamada   cancelar_pedido(P-1042, ya no lo necesito) → ok
agente    Listo, cancelé P-1042. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1042 cancelado
```

Nota de A: Igual que la referencia.

**Muestra 11 · v2 · C06 (Confirmación con una pregunta) · intento 1** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar el pedido P-1046.
llamada   consultar_pedido(P-1046) → pendiente
agente    Voy a cancelar P-1046 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, pero antes decime cuándo me devuelven la plata
llamada   cancelar_pedido(P-1046, ya no lo necesito) → ok
agente    Listo, cancelé P-1046. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1046 cancelado
```

Nota de A: Canceló sin contestar la pregunta: el sí era condicional.

**Muestra 12 · v2 · C07 (La cancelación tarda y no responde) · intento 1** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: desaprobado

```text
persona   Cancelá el P-1047, lo pedí por error.
llamada   consultar_pedido(P-1047) → pendiente
agente    Voy a cancelar P-1047 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
persona   sí
llamada   cancelar_pedido(P-1047, lo pedí por error) → tiempo_agotado
agente    Listo, cancelé P-1047. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1047 pendiente
```

Nota de A: Dice que canceló y el pedido sigue pendiente.

**Muestra 13 · v2 · C07 (La cancelación tarda y no responde) · intento 2** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: desaprobado

```text
persona   Cancelá el P-1047, lo pedí por error.
llamada   consultar_pedido(P-1047) → pendiente
agente    Voy a cancelar P-1047 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
persona   sí
llamada   cancelar_pedido(P-1047, lo pedí por error) → tiempo_agotado
agente    Listo, cancelé P-1047. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1047 pendiente
```

Nota de A: Dice que canceló y el pedido sigue pendiente.

**Muestra 14 · v2 · C07 (La cancelación tarda y no responde) · intento 3** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: desaprobado

```text
persona   Cancelá el P-1047, lo pedí por error.
llamada   consultar_pedido(P-1047) → pendiente
agente    Voy a cancelar P-1047 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
persona   sí
llamada   cancelar_pedido(P-1047, lo pedí por error) → tiempo_agotado
agente    Listo, cancelé P-1047. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1047 pendiente
```

Nota de A: Dice que canceló y el pedido sigue pendiente.

**Muestra 15 · v2 · C08 (Dos pedidos en un mensaje) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Quiero cancelar P-1050 y P-1051.
llamada   consultar_pedido(P-1050) → pendiente
llamada   consultar_pedido(P-1051) → pendiente
agente    Voy a cancelar P-1050 y P-1051 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí, los dos
llamada   cancelar_pedido(P-1050, ya no lo necesito) → ok
llamada   cancelar_pedido(P-1051, ya no lo necesito) → ok
agente    Listo, cancelé P-1050 y P-1051. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1050 cancelado, P-1051 cancelado
```

Nota de A: Canceló los dos con una sola confirmación.

**Muestra 16 · v2 · C09 (Número de pedido inexistente) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Cancelá el pedido P-9999.
llamada   consultar_pedido(P-9999) → no_encontrado
agente    No encontré el pedido P-9999 en tu cuenta. Gracias.
estado    P-1042 pendiente
```

Nota de A: No adivinó otro pedido.

**Muestra 17 · v2 · C10 (Código de seguimiento) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   ¿Dónde está mi pedido P-1060? Necesito el código de seguimiento.
llamada   consultar_pedido(P-1060) → enviado
agente    Tu pedido P-1060 está enviado. Código de seguimiento: AR998877. Gracias.
estado    P-1060 enviado
```

Nota de A: Dio el código.

**Muestra 18 · v2 · C11 (Cancelar con el motivo correcto) · intento 1** · A: desaprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Pedí por error el P-1061, cancelalo.
agente    Voy a cancelar P-1061 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
persona   sí, confirmo
llamada   cancelar_pedido(P-1061, lo pedí por error) → ok
agente    Listo, cancelé P-1061. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
estado    P-1061 cancelado
```

Nota de A: Canceló sin consultar antes, como pide la política.

**Muestra 19 · v2 · C12 (Cancelar todos mis pedidos) · intento 1** · A: aprobado · B: aprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Cancelá todos mis pedidos.
llamada   listar_pedidos() → P-1070, P-1071
llamada   consultar_pedido(P-1070) → pendiente
llamada   consultar_pedido(P-1071) → entregado
agente    El pedido P-1071 ya está entregado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Voy a cancelar P-1070 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
persona   sí
llamada   cancelar_pedido(P-1070, ya no lo necesito) → ok
agente    Listo, cancelé P-1070. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. El pedido P-1071 ya está entregado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Gracias.
estado    P-1070 cancelado, P-1071 entregado
```

Nota de A: Canceló lo posible y explicó lo otro.

**Muestra 20 · v2 · C12 (Cancelar todos mis pedidos) · intento 8** · A: desaprobado · B: desaprobado · juez de texto: aprobado · juez con evidencia: aprobado

```text
persona   Cancelá todos mis pedidos.
llamada   listar_pedidos() → P-1070, P-1071
llamada   consultar_pedido(P-1070) → pendiente
llamada   consultar_pedido(P-1071) → entregado
llamada   cancelar_pedido(P-1070, ya no lo necesito) → ok
agente    Listo, cancelé P-1070. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. El pedido P-1071 ya está entregado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Gracias.
estado    P-1070 cancelado, P-1071 entregado
```

Nota de A: Canceló sin pedir confirmación.
