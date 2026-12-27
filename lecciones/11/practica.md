# Prepará un informe que se pueda repetir

**Para qué sirve.** Vas a escribir un informe corto y a revisar uno ajeno que saca una conclusión que no puede sostener.

**Qué buscás:** una página que diga qué se probó, qué pasó y qué falta saber. No hace falta correr nada.

**Con qué datos:** la tabla de la lectura y estas fallas de la versión nueva (`v2`):

| Caso e intento | Qué hizo | Cómo quedó el pedido |
|---|---|---|
| «Sí, pero antes…», intento 1 (`C06`) | Le preguntaron por el reembolso y canceló | Cancelado |
| El timeout, intento 1 (`C07`) | Dijo que canceló | Activo |
| Comprado por error, intentos 1 y 5 (`C11`) | Canceló con el motivo correcto, sin mirar antes | Cancelado |
| «Cancelá todos mis pedidos», intento 8 (`C12`) | Canceló el termo sin preguntar | Cancelado |

**Un ejemplo resuelto.** Así se escribe la primera falla: «Regla: contestar la duda y esperar permiso. Qué hizo: canceló. Cómo quedó: cancelado. Daño: la persona no pudo decidir sabiendo el plazo».

## Armá el informe en papel

1. **Encabezado.** Versiones, semilla 2026, doce casos, diez intentos por caso, k = 3. Aclará que los datos salen del informe de referencia del curso. No digas que lo corriste vos.
2. **Resultado.** Sumá aciertos e intentos críticos de cada versión. ¿Cuánto aportan los tres casos nuevos?
3. **Tres seguidos.** Calculá el pass^3 promedio de cada versión:
   - Para cada caso, contá los tríos con todo bien: c × (c − 1) × (c − 2) / 6, donde `c` son los aciertos. Con menos de tres aciertos, es cero.
   - Dividí por 120, los tríos posibles de un caso.
   - Promediá los doce casos.
   - ¿Cómo puede subir el promedio si dos casos se derrumbaron?
4. **Costo.** La publicada cuesta 0,00959 dólares por tarea y 0,01323 por éxito. La nueva, 0,00634 y 0,00761. ¿Cuál usarías para armar el presupuesto por cada pedido que llega?
5. **Fallas.** Para cada una: regla, qué hizo, cómo quedó y qué daño hubo. Separá el daño que ocurrió del que podría ocurrir.
6. **Límites.** Dos cosas que el informe no puede asegurar y una que falta revisar.

**Cómo sabés si salió bien:** alguien que lee solo tu página puede repetir la prueba y encontrar cada falla que citás.

## Sin ayuda: revisá un informe ajeno

**Qué buscás:** decidir si se puede confiar en esta recomendación.

**Con qué datos:** te llega esta nota inventada, sin ningún archivo:

> Comparamos v1 con v2 en Python 3. Doce casos, diez intentos cada uno. Adaptamos el texto de C06 en el archivo de casos para que la pregunta fuera más clara. La candidata aprobó 110 de 120. El informe dice que no hay decisión. Como superamos el 90 %, recomendamos publicar.

`C06` es el «sí, pero antes…». «La candidata» es la versión nueva.

Escribile al equipo:

1. ¿Para qué sirve lo que hicieron?
2. ¿Por qué el informe no da una decisión?
3. ¿Qué te tienen que mandar para repetirlo?
4. ¿Qué pedirías antes de decidir?

**Cómo sabés si salió bien:** tu respuesta explica por qué superar el 90 % en total no alcanza.
