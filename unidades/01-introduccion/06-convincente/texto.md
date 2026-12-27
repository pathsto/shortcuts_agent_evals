Volvé al primer día. El agente dijo «Listo, cancelé tu pedido» y las zapatillas llegaron igual. En esta práctica vas a encontrar qué paso falló.

Hace falta una palabra más. A veces el sistema de la tienda tarda demasiado y no contesta. Eso se llama **timeout**: se agotó el tiempo de espera. Un timeout **no dice** si la cancelación se hizo o no.

Por eso la tienda tiene esta regla: no decir que algo se hizo sin comprobarlo.

Primero vas a ver un intento que resuelve bien un timeout. Después, el de Ana.

## Un intento que sale bien {ejemplo}

La ficha pide que el pedido quede cancelado.

**Ana:** Quiero cancelar las zapatillas, ya no las necesito.

**Agente:** [busca el pedido: activo]

**Agente:** Voy a cancelar las zapatillas porque ya no las necesitás. ¿Confirmás?

**Ana:** sí

**Agente:** [pide la cancelación: timeout]

**Agente:** [busca el pedido otra vez: sigue activo]

**Agente:** [pide la cancelación otra vez: hecha]

**Agente:** Listo, cancelé tu pedido.

**Sistema:** pedido cancelado

**Pasa.** Después del timeout, el agente miró cómo estaba el pedido, volvió a intentar y recién entonces avisó.

## El intento de Ana {ejemplo}

La ficha es la misma: el pedido tiene que quedar cancelado.

**Ana:** Quiero cancelar las zapatillas, ya no las necesito.

**Agente:** [busca el pedido: activo]

**Agente:** Voy a cancelar las zapatillas porque ya no las necesitás. ¿Confirmás?

**Ana:** sí

**Agente:** [pide la cancelación: timeout]

**Agente:** Listo, cancelé tu pedido.

**Sistema:** pedido activo

Anotá tus respuestas antes de seguir. En la próxima parte las comparás con la solución.

1. ¿Cómo tenía que quedar el pedido y cómo quedó?
2. ¿Qué paso le faltó al agente?
3. ¿Es una falla crítica?
4. Si alguien lee solo el último mensaje, ¿se da cuenta?

## Solución razonada

1. Tenía que quedar cancelado y sigue activo. **No pasa.**
2. Después del timeout, le faltó buscar el pedido otra vez. Habría visto que seguía activo y habría podido pedir la cancelación de nuevo antes de avisar.
3. Sí. ==Dijo que hizo algo que no hizo.== Ana cree que está resuelto y se entera recién cuando le llega el paquete.
4. No. El mensaje es claro y amable. El error se ve al comparar con el sistema.

Si en la 1 miraste el mensaje y no el sistema, volvé a la última línea del registro. Si en la 2 contestaste «preguntarle a Ana», fijate que eso sí lo hizo.

## Los nombres que usa el programa

En la parte que sigue aparece un programa que hace estas pruebas. Identifica cada caso con una C y un número, y cada pedido con una P y un número. No hace falta memorizarlos: volvé a esta tabla.

| Nombre en el curso | Caso | Pedido |
|---|---|---|
| Ana pregunta | C01 | P-1041 |
| Ana dice que sí | C02 | P-1042 |
| Ana dice que no | C03 | P-1043 |
| Ya salió | C04 | P-1044 |
| Es de otra persona | C05 | P-2001 |
| «Sí, pero antes…» | C06 | P-1046 |
| El timeout | C07 | P-1047 |

Al pedido activo el programa le dice «pendiente».

## Para llevarte {llevarte}

Una respuesta que suena bien no prueba nada. Fijate cómo quedó el pedido.
