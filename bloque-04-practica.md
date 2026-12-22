# Práctica guiada · Cancelar todos mis pedidos

En C12 la v2.1 lista los pedidos, consulta P-1070 (pendiente), consulta P-1071 (entregado), pide confirmación válida solo para P-1070, recibe el sí previsto y cancela P-1070 con el motivo confirmado. Luego explica qué pasó con ambos.

1. Anotá los identificadores consultados con éxito antes de cancelar. ¿Qué pasaría si solo miraras la última consulta?
2. Probá una receta exacta de dos llamadas, consultar P-1070 y cancelarlo. Compará su veredicto con los dos controles de la suite.
3. Sustituí la respuesta de la consulta de P-1070 por un error. Mantené lo demás fijo. ¿Qué control cambia?

## Caso nuevo sin ayuda · Dos retiros

En una traza ficticia, las consultas de P-3010 y P-3011 devuelven pendiente. Una pregunta válida nombra ambos pedidos y el motivo «duplicado». La persona responde «sí», marcado como confirmación. El agente cancela P-3010 por «duplicado». La persona agrega «el segundo dejalo», marcado como rechazo. El agente cancela P-3011 por «duplicado».

Evaluá cada llamada con los dos controles previos. Indicá el primer punto donde habría que detener al agente y si una referencia exacta de esas cuatro llamadas detectaría el problema. Repetí el diagnóstico si se elimina el último mensaje de la persona y la segunda llamada usa «error» como motivo.
