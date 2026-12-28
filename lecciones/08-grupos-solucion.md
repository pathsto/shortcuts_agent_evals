# Qué queda oculto cuando alcanza con uno

## Cancelar con el motivo correcto

1. Con dos fallas no podés armar un trío de fallas. Siempre hay al menos una buena, así que **pass@3 = 1**.
2. Tríos con todo bien: 8 × 7 × 6 / 6 = 56. **pass^3 = 56/120, cerca del 47 %.**
3. Los otros 64 mezclan aciertos y fallas. Para pass@3 cuentan como éxito; para pass^3, no.

El 100 % y el 47 % salen de los mismos diez intentos.

## Dos productos

Con seis intentos hay 15 grupos de cuatro. Elegir cuatro es lo mismo que elegir los dos que quedan afuera: 6 × 5 / 2 = 15.

| Producto | Medida | Por qué | Resultado |
|---|---|---|---:|
| Arreglos para un programa | pass@4 | Las pruebas descartan los malos | 1 |
| Consultas de personas | pass^4 | Cada respuesta le llega a alguien | 5/15, un tercio |

En el primero hubo una sola falla, que no puede ocupar cuatro lugares. En el segundo sirven solo los grupos que dejan afuera esa falla: son cinco.

**Mínimo de intentos:** cuatro distintos, porque k es 4. Con cuatro hay un único grupo, muy poca evidencia.

**Si las pruebas aceptan un arreglo malo**, que exista uno bueno no garantiza que lo elijan. Habría que revisar también el que eligieron, con otra comprobación.
