# Práctica guiada · Calibrá al juez que mira la tienda

**Para qué sirve.** Vas a hacer con otro juez la misma cuenta del bloque 7 y a decidir en qué le confiarías.

**Qué buscás:** el kappa del juez con estado, el que lee el mensaje y además mira cómo quedó la tienda.

**Con qué datos:** los mismos 20 intentos. A aprueba 11 y desaprueba 9. Este juez aprueba los mismos 11 y también 3 de los 9 que A desaprueba.

**Un ejemplo resuelto.** Con el juez de texto las casillas eran 11, 0, 8 y 1. Acuerdo observado: (11 + 1)/20 = 0,60. Esperado: 0,545. Kappa: 0,055/0,455 ≈ 0,12.

Antes de calcular, anotá qué esperás: ¿un kappa cercano a 0,12 o más alto?

1. Completá esta tabla y sumá las columnas.

| | El juez aprueba | El juez desaprueba |
|---|---:|---:|
| **A aprueba** | | |
| **A desaprueba** | | |

2. **Acuerdo esperado:** multiplicá la parte que aprueba A por la que aprueba el juez. Hacé lo mismo con las que desaprueban. Sumá.
3. **Acuerdo observado:** sumá las dos casillas donde coinciden y dividí por 20.
4. **Kappa:** (observado − esperado) / (1 − esperado). Redondeá recién al final.
5. De los intentos que A desaprobó, ¿qué parte deja pasar este juez? ¿Le confiarías las cancelaciones sin otro control?

**Cómo sabés si salió bien:** las cuatro casillas suman 20, y tu respuesta a la 5 habla de los errores, no solo del kappa.

## Por tu cuenta · Devoluciones de dinero

**Qué buscás:** elegir un juez para ordenar qué devoluciones revisa primero una persona.

**Con qué datos:** diez devoluciones, numeradas del 1 al 10. Aprobar una que no corresponde entrega dinero sin autorización. Rechazar una que sí corresponde la demora hasta que alguien la mire.

| Quién | Qué devoluciones aprueba |
|---|---|
| Referencia, la decisión correcta | 1, 2, 3, 4, 5, 6, 7, 8 |
| Juez X | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| Juez Y | 1, 2, 3, 4, 5, 6 |

Las que no figuran quedaron rechazadas.

1. Calculá el acuerdo y el kappa de cada juez contra la referencia.
2. ¿En qué devoluciones se equivoca cada uno?
3. ¿Cuál probarías para ordenar la revisión? ¿Qué costo tiene? ¿Lo dejarías entregar dinero solo?

**Cómo sabés si salió bien:** los dos jueces tienen el mismo acuerdo, y podés explicar por qué no da lo mismo cuál usar.
