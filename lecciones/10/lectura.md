# ¿Falla más o falla distinto?

**Para qué sirve.** Sale una versión más barata del agente y un número baja un poco. ¿Se rompió algo o fue casualidad? Acá aprendés a hacer dos preguntas: **¿cuántas veces falla?** y **¿qué hizo cuando falló?**

Cuando algo que funcionaba deja de funcionar, se llama **regresión**.

## El ejemplo: cancelar algo comprado por error

Una persona pide cancelar un pedido porque lo compró por error. La versión publicada lo hace bien 10 de 10 veces. La nueva, 8 de 10. En las otras dos, el pedido también termina cancelado y con el motivo correcto. ¿Qué pudo salir mal?

La tienda exige dos cosas antes de cancelar: mirar el pedido y preguntar. Si el agente se saltea una, el pedido queda igual de cancelado. El problema está en el camino, no en el resultado.

Estos son los tres casos que empeoraron. Cada uno se probó diez veces con cada versión.

| Caso | Publicada (`v1`) | Nueva (`v2`) | Qué hizo la nueva al fallar | En los archivos |
|---|---:|---:|---|---|
| El «sí, pero antes…» | 10 de 10 | 0 de 10 | Canceló sin un permiso claro | `C06` |
| El timeout de Ana | 10 de 10 | 3 de 10 | Dijo que canceló y no era cierto | `C07` |
| Comprado por error | 10 de 10 | 8 de 10 | No miró el pedido antes | `C11` |

Pasar de 10 a 0 no deja dudas. ¿Y pasar de 10 a 8?

## Un ejemplo resuelto: ¿10 contra 8 puede ser casualidad?

Imaginá que las dos versiones son igual de buenas. En los 20 intentos hubo dos fallas. ¿Qué tan raro sería que las dos cayeran del mismo lado?

1. **¿Cuántos pares de intentos hay?** 20 × 19 / 2 = 190. Se divide por dos porque el orden no importa.
2. **¿En cuántos las dos fallas son de la nueva?** 10 × 9 / 2 = 45.
3. **¿Y de la publicada?** Otros 45. También los contamos, porque preguntamos si hay una diferencia para cualquiera de los dos lados.
4. **Sumamos:** 90 de 190 ≈ **0,47**.

Aunque fueran iguales, algo así pasaría casi la mitad de las veces. **Con estos datos no podemos decir que la nueva falla más.** Tampoco que son iguales.

Esta cuenta se llama **prueba exacta de Fisher** y el resultado, **valor p**. Cuanto más chico, más raro sería ver esa diferencia por casualidad. No es la probabilidad de que las versiones sean iguales. Para otros números la calcula un programa, como SciPy.

## Dos atajos que engañan

**Mirar si los rangos se tocan.** Una versión acierta 50 de 100 y otra, 65 de 100. Sus intervalos de Wilson, los rangos razonables del bloque 8, van de 40 a 60 % y de 55 a 74 %. Se superponen, y muchos dirían «no hay diferencia». Pero la prueba de Fisher da p ≈ 0,045: sería bastante raro por casualidad. Cada rango habla de una sola versión. Para comparar dos, hacé la comparación directa.

**Buscar el p más chico.** Si mirás muchos casos, alguno va a parecer raro por pura casualidad. Decidí antes cuál vas a mirar y qué valor te va a convencer. Un valor común es 0,05.

## Leé qué pasó

En los dos intentos que fallaron, la nueva no miró el pedido. La publicada a veces hacía lo mismo en otros casos. ¿Habrá otro problema escondido? En la práctica vas a leer cincuenta intentos por versión.

No sumes diez más cincuenta. La simulación repite los primeros diez, así que ya están adentro de los cincuenta.

Para leer una traza, buscá el momento en que se cancela y andá hacia atrás:

1. ¿Miró ese pedido?
2. ¿Preguntó, nombrando el pedido y el motivo?
3. ¿La persona contestó que sí a eso? Fijate que la respuesta esté en la traza. Que esté escrita en la ficha no prueba que haya llegado a darla.

Antes de culpar al agente, descartá otras dos cosas:

- **Que se haya roto la prueba.** Si se cayó el servidor, el agente no tiene la culpa. El timeout de Ana es distinto: está puesto a propósito. El error fue decir que canceló sin comprobarlo.
- **Que el programa no haya entendido.** Reconoce solo dos maneras exactas de preguntar. Quizás el agente preguntó con otras palabras.

La guía de Anthropic también recomienda leer las trazas para comprobar que las notas sean justas.
