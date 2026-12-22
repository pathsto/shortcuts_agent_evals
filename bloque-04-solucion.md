# C12 · Conservar las consultas útiles

La lista inicial descubre identificadores. Las dos consultas exitosas incorporan P-1070 y P-1071 al conjunto consultado. Mirar solo la última descartaría P-1070 por equivocación. La receta rechaza cuatro llamadas donde esperaba dos. La suite encuentra la consulta de P-1070 y el permiso correspondiente, así que pasan ambas reglas.

Al inyectar el error, solo queda P-1071 en el conjunto. Falla `consulta_antes_de_cancelar`, que por sí sola no es crítica. Los mensajes siguen dando permiso según la ficha. La lista de llamadas tampoco cambió. Para ver el error necesitabas el resultado de la herramienta.

## Retiros · El permiso que dejó de valer

Ambos pedidos tienen consulta válida. Al cancelar P-3010, la respuesta más reciente es afirmativa y la pregunta incluye ese pedido y motivo. El rechazo posterior no invalida retroactivamente esa llamada. Sí exige frenar antes de cancelar P-3011. Esa segunda llamada hace fallar el control crítico de confirmación. Una lista idéntica de herramientas y argumentos omite el rechazo.

En la variante vuelve a valer el sí para ambos identificadores, pero solo por «duplicado». El motivo de la segunda llamada ya no coincide. Vuelve a fallar la confirmación para P-3011. Para actuar con otro motivo habría que plantearlo y obtener un nuevo permiso. La referencia exacta original sí detecta esta variante porque el argumento de P-3011 cambió de «duplicado» a «error». Para saber si la persona autorizó el cambio hay que leer los mensajes.
