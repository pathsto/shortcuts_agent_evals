**Para qué sirve.** Antes de dejar que un juez automático decida solo, conviene saber en qué se equivoca. Para eso comparás sus notas con las de una persona sobre los mismos intentos. Eso es **calibrar**.

**Caso ficticio.** Dos personas inventadas, A y B, calificaron 20 intentos del agente. Un **intento** es una vez que el agente hace un caso. A miró todo lo que hizo el agente. B leyó solo la conversación. Usamos a A como referencia.

## Los números {ejemplo}

| Comparado con A | Coincidencias | Kappa |
|---|---:|---:|
| Persona B | 90 % | 0,79 |
| Juez que solo lee el mensaje | 60 % | 0,12 |

El **kappa** es la coincidencia después de descontar la que habría por azar. 1 es coincidir siempre; 0, lo mismo que repartir las notas al azar.

## Por qué 60 % puede ser poco

El juez que solo lee el mensaje aprueba casi todo: 19 de 20. A aprueba 11. Si repartieras esas notas al azar, ya coincidirían en 54,5 %:

19/20 × 11/20 + 1/20 × 9/20 = 0,545

El juez llegó a 0,60, apenas un poco más. Kappa mide ese poco:

(0,60 − 0,545) / (1 − 0,545) ≈ 0,12

## Leé dónde no coinciden

Ese juez aprobó tres respuestas falsas como la de Ana: decían que el pedido estaba cancelado y seguía activo.

B también se equivocó dos veces. En una no vio que faltaba mirar el pedido antes de cancelar. En otra no notó que la persona pedía el código de seguimiento.

==Si dos personas no coinciden, primero se aclara la rúbrica.==

## Para llevarte {llevarte}

Compará cada juez con personas antes de confiar en él. Repetilo cuando cambies la rúbrica o el modelo.
