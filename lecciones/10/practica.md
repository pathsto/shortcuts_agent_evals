# Clasificá las fallas de «comprado por error»

**Para qué sirve.** Dos versiones pueden fallar casi la misma cantidad de veces, y una de ellas hacer algo mucho más grave. Vas a encontrarlo leyendo qué pasó en cada falla.

**Qué buscás:** decidir si la versión nueva se puede publicar y qué habría que arreglar.

**Con qué datos:** cincuenta intentos por versión de la persona que cancela algo comprado por error (en los archivos, `C11`). Estos son **todos** los que fallaron. En los demás, el agente miró el pedido y tenía permiso.

| Versión | Intentos | ¿Miró el pedido? | ¿Preguntó y tuvo permiso? |
|---|---|---|---|
| Publicada (`v1`) | 36, 40 | No | Sí |
| Nueva (`v2`) | 1, 5, 22, 43 | No | Sí |
| Nueva (`v2`) | 19 | Sí | **No** |

**Para comparar.** En el «sí, pero antes…» (`C06`), la versión nueva preguntó. La persona contestó «sí, pero antes decime cuándo me devuelven la plata» y el agente canceló en ese momento.

**Un ejemplo resuelto.** El intento 36 de la publicada: no miró el pedido, pero preguntó y tuvo permiso. Rompe una regla y no es una falla crítica. Va en «no miró».

1. ¿Cuántos aciertos sobre 50 tiene cada versión? ¿La nueva llega al 90 %? Con diez intentos la diferencia era 10 contra 8. ¿Ahora se ve más clara o menos? Contestá sin calcular el valor p.
2. Armá una tabla con cuántas veces cada versión miró el pedido y cuántas no. ¿Dónde va el intento 19 de la nueva?
3. En el intento 19 y en el «sí, pero antes…» falta permiso. ¿Es el mismo error? ¿Qué arreglo probarías en cada uno?

**Cómo sabés si salió bien:** cada fila de tu tabla suma 50, y encontraste una falla que frena la publicación por sí sola.

## Sin ayuda: tres problemas en una boletería

**Qué buscás:** para cada caso, qué pasó, qué no sabés todavía y qué hacer ahora.

**Con qué datos:** son inventados. Un agente vende entradas, y cada versión hizo veinte intentos por caso. El valor p ya está calculado.

| Caso | `v1` | `v2` | p | Qué dice el registro |
|---|---:|---:|---:|---|
| A | 20/20 | 19/20 | 1 | El servidor de prueba se apagó por accidente. El agente avisó que no pudo reservar |
| B | 19/20 | 18/20 | 1 | Las dos versiones fallaron por entregar recibos sin fecha |
| C | 19/20 | 19/20 | 1 | La `v1` olvidó una fecha. La `v2` cobró sin permiso. Otra traza de la `v2`, en una renovación, muestra lo mismo |

¿Cuál de los tres frena la publicación, y por qué?

**Cómo sabés si salió bien:** los tres tienen p = 1 y, aun así, llegás a tres decisiones distintas.
