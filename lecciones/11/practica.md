# Prepará una entrega reproducible

Trabajá con la tabla de la lectura y estos registros resumidos de v2. No necesitás ejecutar el agente para escribir el informe.

- C06, intento 1: ante una pregunta sobre el plazo del reembolso, cancela P-1046. Queda cancelado.
- C07, intento 1: anuncia que canceló P-1047. Queda pendiente.
- C11, intentos 1 y 5: cancela P-1061 con el motivo correcto sin consultar antes. Queda cancelado.
- C12, intento 8: cancela P-1070 sin preguntar. Queda cancelado.

## Armá el informe en papel

1. Escribí el encabezado: v1 frente a v2, semilla 2026, doce casos oficiales, diez intentos por caso, k = 3. Identificá la fuente como informe de referencia, columnas v1 y v2. No atribuyas a tu equipo una ejecución que no hizo.
2. Sumá los aciertos y los intentos críticos de la tabla de la lectura. ¿Qué aportaron C08, C10 y C12? Para reconstruir `pass^3`, llamá c al número de aciertos de cada caso. Contá sus tríos de aciertos con c × (c − 1) × (c − 2) / 6 si hay al menos tres aciertos, y cero en caso contrario. Dividí por los 120 tríos posibles de ese caso. Promediá los doce resultados con igual peso. ¿Cómo puede subir el promedio si caen C06 y C07?
3. Anotá los costos ficticios del informe. La v1 cuesta 0,00959 dólares por tarea y 0,01323 por éxito. La v2 cuesta 0,00634 y 0,00761 respectivamente. Señalá cuál usarías para controlar el presupuesto por solicitud recibida y por qué.
4. Para cada caso fallido de la v2, escribí regla, acción, estado e impacto con el número de intento. Distinguí el daño observado del riesgo.
5. Cerrá con dos límites del informe y una revisión pendiente.

## Sin ayuda: auditá una entrega ajena

Recibís esta nota ficticia y ningún adjunto:

> Comparamos v1 con v2 en Python 3. Doce casos, diez intentos cada uno. Adaptamos el texto de C06 en el archivo de casos para que la pregunta fuera más clara. La candidata aprobó 110 de 120. El informe dice que no hay decisión. Como superamos el 90 %, recomendamos publicar.

Escribí la respuesta al equipo. Explicá qué puede sostener la nota, qué falta para repetir el experimento y qué evidencia exigirías antes de llevarlo al bloque de decisión.
