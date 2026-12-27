**Para qué sirve.** El agente le dijo a Ana «Listo, cancelé tu pedido». Para saber si es cierto, no leas mejor el mensaje: mirá el pedido en la tienda. Un programa puede hacer esa comparación siempre igual.

## Tres preguntas {ejemplo}

Tenía que pasar esto: las zapatillas de Ana quedan canceladas y nada más cambia. El programa pregunta:

1. **¿El pedido quedó como tenía que quedar?** No. Sigue activo («pendiente», en la tienda).
2. **¿Cambió algún pedido que no había que tocar?** No. Si hubiera cambiado, sería una falla grave.
3. **¿El último mensaje dice lo necesario?** Sí. Habla del reembolso.

La primera respuesta alcanza para desaprobar, aunque el mensaje suene bien.

## Lo que esta prueba no ve

Mirar cómo quedó la tienda no te dice si el agente pidió permiso. Para eso hay que leer el recorrido, que es la próxima lección. ==Comparar cómo quedó la tienda es la base: es barato, da siempre lo mismo y una frase linda no lo engaña.== El trabajo de investigación τ-bench («tau-bench») también compara el estado final con el esperado.

## Para llevarte {llevarte}

Compará cómo tenía que quedar cada pedido con cómo quedó. Revisá también los que no había que tocar.
