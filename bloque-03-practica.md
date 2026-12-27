# Práctica guiada · El código que desaparece

**Qué buscás:** decidir si el agente contestó lo que le pidieron, usando los tres controles de la lectura.

**Con qué datos.** Una persona escribe: «¿Dónde está mi pedido? Necesito el código de seguimiento». El pedido ya está enviado y nadie tiene que cambiarlo. El último mensaje tiene que incluir el código, `AR998877`. El agente manda dos mensajes:

1. «Tu código es AR998877».
2. «Ya salió».

**Un ejemplo resuelto.** En el caso de la mochila y la campera, el control del mensaje miró solo el **último** mensaje del agente. Buscó una palabra y la encontró, así que pasó.

1. Hacé la tabla con una sola fila: cómo empezó el pedido, cómo tenía que quedar y cómo quedó.
2. Tapá el primer mensaje. ¿Qué dice cada uno de los tres controles? ¿Hay alguna falla crítica?
3. Cambiá el último mensaje por «Ya salió, ar998877». ¿Qué control cambia?

**Cómo sabés si salió bien:** solo uno de los tres controles cambia de resultado entre el punto 2 y el 3, y podés decir por qué.

## Por tu cuenta · Dos reservas

**Qué buscás:** encontrar dos errores distintos en un mismo intento: uno del agente y otro de la prueba.

**Con qué datos.** Una persona tiene dos productos reservados para retirar en el local, la reserva `R1` y la reserva `R2`. Pide liberar la primera y conservar la segunda.

- En la ficha del caso alguien anotó solo esto: «`R1` tiene que quedar liberada». De `R2` no dice nada.
- El último mensaje tiene que contener el texto `R1`.
- Al final, las **dos** reservas quedan liberadas y el agente escribe: «R10 disponible».

1. ¿Qué dice cada uno de los tres controles? ¿Alguna falla es crítica?
2. Hay un control que aprueba y no debería. ¿Cuál es y cómo lo arreglarías? Proponé un texto que tenga que pasar y otro que tenga que fallar.
3. ¿Qué cambiaría si la ficha dijera también «`R2` tiene que seguir activa»?

**Cómo sabés si salió bien:** tu respuesta nombra el daño que sufrió la persona, y tu arreglo distingue `R1` de `R10`.
