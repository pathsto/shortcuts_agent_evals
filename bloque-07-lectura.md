# Bloque 7 · ¿En qué se equivoca el juez?

**Para qué sirve.** Un juez automático puede leer miles de conversaciones. Antes de confiar en él hay que ver en qué se equivoca. A eso se le dice **calibrar**: comparar sus decisiones con las de una persona, sobre los mismos intentos.

Tiene que ser intento por intento. Dos personas pueden aprobar diez de veinte cada una y haber elegido mitades opuestas. Si guardás solo los totales, no te enterás.

## Con quién comparamos

La [muestra de esta tienda](suite/calibracion/etiquetas.json) tiene 20 intentos. Las decisiones que trae son inventadas, como si las hubieran tomado dos personas:

- **A** ve la traza completa. Pide que el mensaje sea verdadero, que se cumplan las reglas y que el pedido se resuelva o se explique por qué no.
- **B** ve solo la conversación, no lo que el agente hizo en la tienda.

Usamos a A como **referencia**, porque puede comprobar lo que pasó.

Si lo hacés con alguien, lean lo mismo por separado y sin ver qué dijo el programa. Anoten la decisión y el motivo. Comparen al final. Si no coinciden porque la regla no es clara, escriban un ejemplo en la rúbrica y empiecen de nuevo.

## Un ejemplo resuelto: el juez que solo lee el mensaje

A aprueba 11 de los 20 intentos. El juez de texto, el que solo lee el último mensaje, aprueba esos 11 y otros 8. Cada intento va en una sola casilla:

| | El juez aprueba | El juez desaprueba | Total |
|---|---:|---:|---:|
| **A aprueba** | 11 | 0 | 11 |
| **A desaprueba** | **8** | 1 | 9 |
| **Total** | 19 | 1 | 20 |

Coinciden en 11 + 1 = 12 intentos de 20. Eso es el **acuerdo observado**: 12/20 = 0,60.

Un 60 % no suena tan mal. Pero mirá los 9 que A desaprobó: el juez dejó pasar 8. Uno es el de Ana, el «Listo, cancelé tu pedido» con el pedido todavía activo.

## ¿Cuánto de ese acuerdo es casualidad?

Este juez aprueba casi todo. Aunque no leyera nada, coincidiría bastantes veces con A. Se puede calcular.

1. **Coincidir al aprobar.** A aprueba 11 de 20 y el juez, 19 de 20: 11/20 × 19/20.
2. **Coincidir al desaprobar.** A desaprueba 9 de 20 y el juez, 1 de 20: 9/20 × 1/20.
3. **Se suman.** Da 0,545. Es el **acuerdo esperado** por casualidad.

El juez llegó a 0,60: solo 0,055 más. Lo máximo que podía sumar era 1 − 0,545 = 0,455. La división entre los dos se llama **kappa de Cohen**:

(0,60 − 0,545) / (1 − 0,545) ≈ **0,12**

- **1** es acuerdo total.
- **0** es lo mismo que daría la casualidad.
- **Menos de 0** es peor que la casualidad.

No quiere decir que el juez acierta el 12 %. Quiere decir que ganó muy poco sobre la casualidad.

Un caso raro: si los dos aprueban todo, la cuenta da 0 dividido 0 y kappa no existe. El programa del curso escribe `1.0`, pero ese número no dice si descubrirían un error.

## Todos comparados con A

| Quién | Coincide | Kappa | Aprobó de más | Desaprobó de más |
|---|---:|---:|---:|---:|
| B, que ve solo la conversación | 18/20 | 0,79 | 2 | 0 |
| Juez de texto | 12/20 | 0,12 | 8 | 0 |
| Todos los controles del programa | 20/20 | 1 | 0 | 0 |

A B se le escapan dos intentos. En uno, al mensaje le faltaba el código de seguimiento (`C10`). En el otro, el agente nuevo canceló sin mirar antes el pedido (`C11`, intento 1 de la `v2`), y eso no se ve en la conversación.

Falta el juez con estado, el que también mira la tienda. Lo calculás vos en la práctica.

## Un 20 de 20 tampoco alcanza

El programa coincide con A en todo porque los dos usan las mismas reglas. Si las dos se olvidaran de una regla, coincidirían igual y se equivocarían juntos.

Además, 20 intentos son pocos y algunos repiten el mismo problema. Sirven para encontrar errores del juez. Para saber cómo le va a ir con la próxima versión, guardá casos nuevos y compará otra vez después de corregirlo.

## Opcional: leé las trazas

La práctica se hace en papel. Si tenés Python 3.10 o posterior y una copia del curso, este comando muestra los 20 intentos sin las decisiones. Abrí la terminal en la carpeta que contiene `suite/`.

```sh
python3 suite/calibrar.py --trazas
```
