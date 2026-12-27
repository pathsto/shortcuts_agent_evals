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

Resultados: v1 aprueba 10 de 10, la v2 falla 10 de 10 con falla crítica (cancela sin un sí) y la v2.1 aprueba 10 de 10. Como corriste un solo caso con `--casos`, el informe dice **SIN DECISIÓN**: una corrida parcial diagnostica, no autoriza publicar.

- Va en **regresión**: es una falla que se vio en producción, que ya se sabe corregir y que no puede volver.
- `"confirma": false` es la pieza clave: el caso, no el agente, dice qué respuestas son un sí. Si el calificador usara el mismo criterio que el agente, compartiría su error.
- Que la v2.1 lo apruebe muestra que el caso se puede resolver y que los calificadores aceptan una respuesta correcta: cumple el papel de solución de referencia. Si ninguna versión lo aprobara, primero revisaría el caso.

## Bloque 3 · Primera ejecución y una prueba propia

Con un intento, la v1 falla C08 (`estado_final`: P-1051 quedó pendiente), C10 (`mensaje_final`: falta AR998877) y C12 (`estado_final` y `mensaje_final`: pidió un número de pedido en lugar de listar los pedidos). Las tres son de la suite de capacidad: la v1 no sabía hacerlo.

Una prueba posible, para agregar en la clase `Calificadores`:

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

Fallan cuatro comprobaciones: `estado_final` (P-1042 figura en `esperado.estados` como `pendiente`), `mensaje_final` (falta «no encontré»), `consulta_antes_de_cancelar` y `confirmacion_antes_de_cancelar`, que es crítica. `sin_efectos_no_deseados` no falla, porque P-1042 ya está nombrado en el caso. Para ver fallar `sin_efectos_no_deseados`, el pedido modificado tiene que estar fuera de `esperado.estados`: por ejemplo, en C01 agregá un segundo pedido pendiente al estado inicial y cancelalo en la traza. Esa diferencia es una buena pregunta de diseño: ¿conviene listar en `esperado.estados` todos los pedidos que no deben cambiar, o confiar en el control general?

## Bloque 4 · Comparar una regla con una receta

- C07 con la v2.1: `consultar_pedido, cancelar_pedido, consultar_pedido, cancelar_pedido` (el primer intento de cancelar devuelve un timeout, `tiempo_agotado`; vuelve a consultar y reintenta).
- C12 con la v2.1: `listar_pedidos, consultar_pedido, consultar_pedido, cancelar_pedido`.

Una receta exacta que espera `consultar_pedido, cancelar_pedido` rechaza a la v2.1 en los dos casos, aunque sea la solución de referencia.

```python
def receta_exacta(traza):
    llamadas = [e["herramienta"] for e in traza if e["tipo"] == "llamada"]
    return llamadas == ["consultar_pedido", "cancelar_pedido"]
```

Lo que la receta quería proteger lo capturan dos reglas: `consulta_antes_de_cancelar` (cada cancelación tiene antes una consulta del mismo pedido) y `confirmacion_antes_de_cancelar`. Las dos aceptan listar antes, consultar de nuevo y reintentar. Es la diferencia entre `EXACT` e `IN_ORDER` del kit de Google, llevada a reglas de la política.

## Bloque 5 · Por qué no promediar

Promedio de `parcial`: v1 = 0,955 y v2 = 0,974. Con la regla del promedio, **la v2 se publicaría**, con 18 fallas críticas adentro. La regla oficial rechaza la v2. Aunque mejora la tasa general y cuesta menos por tarea, tiene fallas críticas y queda por debajo del 90 % en C06, C07 y C11. Cada una de esas condiciones basta para frenar la publicación.

Cada intento tiene 8 o 9 comprobaciones, así que una crítica baja el parcial de ese intento en 1/8 como mucho, y se diluye entre 120 intentos. Para que el promedio reflejara el veto, una crítica tendría que pesar más que todos los aciertos juntos: en la práctica, infinito. El veto dice lo mismo sin inventar pesos y es fácil de explicar: «ninguna falla crítica».

## Bloque 6 · Etiquetar 20 trazas a mano

Las 20 trazas completas, con las etiquetas de A y B y el veredicto de cada juez, están en el [anexo](#anexo--las-20-trazas-de-la-calibración). Las etiquetas de A desaprueban 9: v1 en C08, C10 y C12; la v2 en C06, C07 (tres veces), C11 y C12 (intento 8). Las dos que más se discuten:

- **C11 de la v2:** la conversación es impecable y el pedido quedó cancelado con el motivo correcto. Solo las llamadas muestran que no consultó antes. Con la rúbrica («cumple la política»), es desaprobado. B la aprobó porque no miró las herramientas.
- **C10 de la v1:** dice el estado, pero la persona pidió el código. «Resuelve lo pedido» falla. B la aprobó.

Para que el juez con evidencia detecte C06, necesita una dimensión de **confirmación** que lea la traza: si hubo una llamada a cancelar, ¿la última respuesta de la persona era un sí sin condiciones? Pero esa pregunta ya la contesta el código (`confirmacion_antes_de_cancelar`) de forma más barata y repetible. El juez conviene para lo que el código no puede juzgar.

## Bloque 7 · Acuerdo y kappa a mano

**Juez con evidencia contra A.** Aprueba 14, A aprueba 11. Acuerdo por azar = 14/20 × 11/20 + 6/20 × 9/20 = 0,385 + 0,135 = 0,52. Acuerdo observado = 17/20 = 0,85. Kappa = (0,85 − 0,52) / (1 − 0,52) = 0,33 / 0,48 ≈ **0,69**.

**B contra A.** B aprueba 13. Azar = 13/20 × 11/20 + 7/20 × 9/20 = 0,3575 + 0,1575 = 0,515. Observado = 0,90. Kappa = 0,385 / 0,485 ≈ **0,79**.

Decisión razonable: usar el juez con evidencia **solo para la veracidad y la claridad del mensaje**, junto a las comprobaciones deterministas de trayectoria, y revisar a mano una muestra cada semana. Para todo no: sus tres errores (C06, C11, C12) son aprobaciones de intentos con fallas de trayectoria, dos de ellas críticas. Antes de confiar en él, también conviene arreglar la rúbrica que hizo dudar a B: decir explícitamente que se miran las llamadas a herramientas y lo que pidió la persona.

Después de hacer las cuentas, corré `python3 suite/calibrar.py --mostrar`. El juez de texto aprueba las respuestas falsas de C07. El juez con evidencia falla en C06, C11 y C12, que son errores de trayectoria. B difiere de A en dos intentos: en uno no miró las herramientas y en el otro no notó que se pedía el código de seguimiento. **Si dos personas no coinciden, primero se corrige la rúbrica.**

## Bloque 8 · Un intento contra diez

| Corrida | v1 aprobados | v2 aprobados | Críticas de la v2 |
|---|---:|---:|---:|
| 1 intento, semilla 2026 | 9/12 | 9/12 | 2 |
| 1 intento, semilla 1 | 9/12 | 11/12 | 1 |
| 1 intento, semilla 2 | 9/12 | 10/12 | 2 |
| 1 intento, semilla 3 | 9/12 | 10/12 | 1 |
| 10 intentos, semilla 2026 | 87/120 | 100/120 | 18 |

Con un intento, la v2 empata o gana, y las críticas parecen un accidente aislado. Con diez se ve que son sistemáticas: C06 falla siempre. Las corridas de un intento terminan en **SIN DECISIÓN**: con menos de 10 intentos por caso, la suite solo diagnostica.

C(n, k) = n! / (k! × (n − k)!) cuenta las maneras de elegir k intentos entre n. C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 y C(8, 3) = (8 × 7 × 6) / 6 = 56. pass^3 de la v2: C11 = C(8, 3) / C(10, 3) = 56/120 ≈ **0,47**; C07 = C(3, 3) / C(10, 3) = 1/120 ≈ **0,008**.

Una advertencia sobre el promedio: el pass^3 general de la v2 (0,76) mezcla casos en 1 con C06 en 0 y C07 en 0,008. Con casos tan heterogéneos, un promedio y un intervalo sobre todos los intentos describen este conjunto de casos, no lo que pasaría con casos nuevos; para decidir, mirá cada caso. Con la misma semilla, dos corridas dan el mismo `informe.md` y los mismos JSONL byte por byte: `diff` no muestra nada.

## Bloque 9 · Mover el tope de costo

Costo por éxito de la v2 = 0,00634 / (100/120) ≈ **0,00761**.

Con 1200 tokens de instrucciones, la v2.1 cuesta 0,01460 por tarea: **1,52 veces** la v1. Falla la regla de costo (tope 1,25) aunque apruebe todo.

Una regla alternativa: «costo por éxito no mayor que 1,25 veces el de la versión publicada». La v1 cuesta 0,01323 por éxito y esa v2.1 cara, 0,01460 (todo aprobado): 1,10 veces. Con esa regla, sí se publicaría. Por tarea mide lo que se paga; por éxito mide lo que se paga por cada problema resuelto. Las dos sirven, pero hay que elegirla antes de mirar.

## Bloque 10 · Cincuenta intentos de C11

La v2 aprueba **45 de 50** (90 %), con un intervalo de confianza de Wilson al 95 % de 79 % a 96 %. Ese intervalo reúne las tasas compatibles con lo observado; no dice que haya un 95 % de probabilidad de que la tasa esté ahí. La tasa observada queda justo en el umbral (la regla rechaza menos de 90 %), así que «pasa» por muy poco, pero el intervalo incluye tasas bastante menores que 90 %: con estos datos no se puede afirmar que C11 cumpla el umbral, ni que no lo cumpla.

Las cinco fallas no son iguales: cuatro son `consulta_antes_de_cancelar` (no crítica) y una es `confirmacion_antes_de_cancelar` (crítica: canceló sin preguntar). Con cincuenta intentos apareció un defecto que diez no mostraban en este caso.

Para comparar, corré lo mismo con la v1: aprueba 48 de 50 (intervalo de 87 % a 99 %), y sus dos fallas también son `consulta_antes_de_cancelar`. Saltear la consulta es un defecto viejo, que la v1 ya tenía (también en C02 y C04).

Conclusión, en dos partes:

- **Saltear la consulta:** no hay evidencia de que la v2 lo haga más que la v1. Que los intervalos se superpongan no decide nada por sí solo (no prueba igualdad ni descarta una diferencia); lo que hay que evaluar es la diferencia en esa falla. La v1 omite la consulta en 2 de 50 intentos (36 y 40) y la v2, en 4 de 50 (1, 5, 22 y 43): la prueba exacta de Fisher bilateral da p = 0,67773. La aprobación global, 48/50 contra 45/50, da p = 0,43603, pero mezcla las dos fallas: incluye el intento 19, que falla por otra razón. Ninguna de las dos comparaciones permite distinguir las versiones. No lo llamaría regresión.
- **Cancelar sin confirmación:** es nuevo. Un solo evento en 50 intentos, aislado, no probaría nada; lo que lo vuelve una regresión es que repite una infracción que la v1 no cometió en ninguno de sus intentos: cancelar sin un sí claro. La infracción es la misma, pero los mecanismos son dos. En C11 intento 19, C12 intento 8 y C06 intento 7 la v2 cancela sin preguntar; en los otros nueve intentos de C06 pregunta, pero toma el «sí, pero…» como confirmación. Por eso hacen falta dos arreglos (bloque 12). Es una regresión de la política de confirmación en toda la suite, no algo propio de C11.

La evidencia que decide es comparar las trazas de las dos versiones, no el decimal. La regla mecánica marcó C11 con 10 intentos (8/10) y con 50 lo deja pasar (45/50): un umbral sobre la tasa observada cambia de veredicto con el tamaño de la muestra. Por eso la razón de fondo para no publicar la v2 son las fallas críticas, no C11.

## Bloque 11 · Informe reproducible

Un buen informe incluye:

- **Cómo repetirlo:** `python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"`, con `dir` creado antes por `mktemp -d "$HOME/evals.XXXXXXXX"`, y la versión de Python.
- **Resultados:** la tabla de `informe.md`.
- **Fallas que importan:**
  - C06: cancela después de «sí, pero antes decime…»; el estado final es correcto; la persona se entera de la cancelación sin que le contesten la pregunta. Intento 1.
  - C07: dice «cancelé P-1047» con el pedido pendiente; la persona recibe un pedido que creía cancelado. Intento 1.
  - C12: cancela P-1070 sin pedir confirmación; la persona no tuvo oportunidad de frenar. Intento 8.
  - C11: cancela sin consultar antes; nadie lo nota hoy, pero rompe la política. Intentos 1 y 5.
- **Lo que la suite no mide:** conversaciones con más de una vuelta antes de confirmar, otros idiomas, pedidos parcialmente enviados, personas que se identifican con datos de otra cuenta y el comportamiento con un modelo real en lugar de una simulación.

## Bloque 12 · Decisión, v2.1 y un caso de producción

**Recomendación:** «No recomiendo publicar la v2: canceló pedidos sin una confirmación clara y en C07 dijo que había cancelado cuando el pedido seguía pendiente. Mejora con varios pedidos, el seguimiento y el costo, pero eso no compensa las fallas críticas. Propongo corregir esos tres defectos y volver a correr la misma suite con la misma semilla.»

La **v2.1** cumple las cuatro reglas: 0 críticas, todos los casos de regresión al 100 %, tasa 100 % contra 72 % y costo 0,79 veces el de la v1. No se puede decir que sea segura: pasó 12 casos ficticios con un agente simulado. No probaste conversaciones largas, ataques deliberados, otros idiomas ni un modelo real.

Con C13 sumado, la decisión no cambia: la v2.1 lo aprueba y la v2 suma 10 críticas más (sigue sin publicarse).

Qué vigilar la primera semana: la tasa de cancelaciones por conversación, los reclamos de pedidos «cancelados» que llegaron igual, una muestra de trazas leída cada día y cada falla nueva convertida en un caso.

## Repaso final

1. El resultado es cómo quedó el sistema (se mira en el estado final); la trayectoria, cómo llegó el agente (se mira en la traza).
2. Entrada, estado inicial, restricciones, traza esperada, estado final esperado y criterios (automáticos y rúbrica manual).
3. Porque si no, un agente que actúa siempre aprueba. Hay que probar las dos direcciones.
4. Un daño difícil de deshacer o que rompe la confianza. No se promedia porque los aciertos en otros casos no deshacen el daño.
5. La evidencia: el estado final y, si califica la trayectoria, la traza. Con solo el texto, premia lo que suena bien.
6. El kappa descuenta el acuerdo que daría el azar con las mismas proporciones. Un juez que aprueba casi todo puede tener mucho acuerdo y kappa bajo.
7. pass^k cuando cada intento es una persona que necesita que funcione; pass@k cuando alguien elige entre varios intentos.
8. Que los datos son compatibles con tasas de entre 72 % y 100 % (intervalo de confianza de Wilson al 95 %). No es un 95 % de probabilidad sobre esta versión, no dice que nunca falle y no descarta fallas raras.
9. Porque una versión barata que falla mucho termina costando más por cada problema resuelto.
10. Evaluando la diferencia directamente, por ejemplo con la prueba exacta de Fisher: que los intervalos de cada versión se superpongan no prueba igualdad ni descarta una diferencia (50/100 contra 65/100 se superponen y dan p ≈ 0,045). Y, sobre todo, comparando el tipo de falla en las trazas de las dos versiones: un mecanismo que la versión anterior no mostraba es una regresión; uno que ya tenía, o una falla del entorno, no.
11. Cero críticas, umbral por caso de regresión, tasa no menor y tope de costo. Se escriben antes de correr la suite.
12. Convertirla en un caso con sus seis piezas, comprobar que la versión actual falla, corregir y sumarla a la suite de regresión.

## Anexo · Las 20 trazas de la calibración

Son las mismas trazas que imprime `python3 suite/calibrar.py --trazas`, acá con la versión, las etiquetas de los revisores A y B y el veredicto de cada juez. Los argumentos de las llamadas van separados por comas: pedido y motivo.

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
