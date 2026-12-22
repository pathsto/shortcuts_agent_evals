Hay dos maneras de revisar una trayectoria. Una compara la lista completa de herramientas con la esperada. La otra solo verifica las reglas que no se pueden romper.

## Tres niveles de exigencia {ejemplo}

El kit de agentes de Google ofrece tres modos para comparar llamadas: **exacto** (la misma lista en el mismo orden), **en orden** (las esperadas aparecen en ese orden, aunque haya otras en el medio) y **en cualquier orden**.

En C12, un agente que primero lista los pedidos y otro que consulta cada uno pueden ser correctos. El modo exacto rechazaría a uno de los dos.

## Reglas de la política

La suite revisa reglas, no recetas: ==cada llamada a cancelar tiene que venir después de una consulta del mismo pedido y de un sí explícito a una pregunta que nombre la cancelación, el pedido y el motivo==. La regla de confirmar viene de la política retail de τ-bench. Mencionar el pedido sin preguntar, o preguntar sin el motivo, no alcanza. Un reintento después de un tiempo agotado no necesita otra confirmación: la última intervención de la persona sigue siendo el sí.

## Para llevarte {llevarte}

Escribí la trayectoria como reglas que protegen a la persona. Dejá libre el resto del camino.
