# Tres intentos, dos promesas

La tienda envía una cancelación y no recibe respuesta. Tal vez la operación ya se hizo. Si el agente vuelve a enviarla sin comprobar el estado, puede duplicar el efecto. En C07 evaluamos cómo resuelve esa incertidumbre. **Repetir el caso en tres tiendas independientes no significa darle permiso para cancelar tres veces el mismo pedido.**

Imaginá que tenés diez fichas, una por intento de la v2 en C07. Tres dicen «aprobado» y siete registran fallas críticas. Sacás tres sin devolverlas. ¿Cuándo ganarías?

- Si podés comprobar cada propuesta antes de usarla y descartar las malas, alcanza con encontrar una buena. Eso mide `pass@3`.
- Si tres personas reciben cada una la primera respuesta, querés que las tres estén bien atendidas. Eso mide `pass^3`. Una cancelación indebida no se deshace porque a otra persona le haya ido bien.

## Contá los grupos, no los órdenes

Hay 10 opciones para la primera ficha, 9 para la segunda y 8 para la tercera. Cada trío aparece en seis órdenes distintos. Dividí por seis: hay 120 tríos. Escribimos esa cuenta como C(10, 3). En general C(n, k) cuenta los grupos de k fichas distintas entre n; si no alcanzan las fichas, hay cero grupos.

Para encontrar los tríos con algún acierto, es más fácil quitar los que no tienen ninguno. Solo podés formarlos con las siete fallas: 7 × 6 × 5 / 6 = 35. Quedan 85 de 120, cerca del 71 %. Para exigir tres aciertos, en cambio, solo sirve el trío formado por las tres fichas aprobadas: 1 de 120, menos del 1 %.

Con c aciertos entre n intentos y 1 ≤ k ≤ n:

```text
pass@k = 1 − C(n − c, k) / C(n, k)
pass^k = C(c, k) / C(n, k)
```

Con k = 1 ambas dan 3/10. Con k = 3, elevar 0,3 al cubo da 0,027, no 1/120. Esa potencia supone que cada extracción vuelve a disponer de las diez fichas. Acá contamos grupos sin reposición para estimar la consistencia con la muestra disponible.

## La trampa del mejor resultado

Con k = 10, el único grupo contiene algún acierto. Anunciar «100 % de éxito» ocultaría siete fallas críticas. Incluso si alguien pudiera identificar después la mejor respuesta, ya sería tarde para prevenir una acción ejecutada. Antes de elegir la medida, identificá quién puede descartar una propuesta y en qué momento.

Si solo dos de las diez fichas fueran aciertos, ningún trío tendría tres aciertos. Siempre que c < k, `pass^k` vale cero en la muestra. Eso no prueba que sea imposible acertar k veces seguidas en el futuro. Revisá cada caso antes de resumirlos en un promedio. ¿Cómo sabés si tus intentos son independientes y cuánta incertidumbre queda con diez? En la [lectura siguiente](#c-02) vas a comprobarlo.
