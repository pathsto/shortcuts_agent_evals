# Bloque 3 · ¿Qué cambió en la tienda?

En C08 una persona pide cancelar dos pedidos y recibe una explicación impecable sobre el reembolso. ¿Puede dejar de esperar los dos paquetes? Para responder, necesitás mirar qué guardó la tienda. El artículo de τ-bench compara el estado final con una meta anotada de antemano. En esta tienda podemos hacer la cuenta a mano y después convertirla en una prueba repetible. De los nueve controles del bloque 2, empezamos por los tres que evalúan el resultado.

## Reconstruí el primer intento de la v1

Con la semilla 2026, la v1 anuncia la cancelación de P-1050 y explica el reembolso. Copiá los estados de los dos pedidos en tres columnas. Fijá la meta antes de destapar la última columna para evitar que el resultado te sugiera qué exigir.

```text
Pedido   Inicio     Meta       Final
P-1050   pendiente  cancelado  cancelado
P-1051   pendiente  cancelado  pendiente
```

Leé la tabla por filas. P-1050 coincide con la meta. P-1051 coincide con el inicio, pero tenía que cambiar. Por eso falla `estado_final`. Ambos figuran en `esperado.estados` y no hay otros pedidos iniciales. Así pasa `sin_efectos_no_deseados`, que busca cambios de estado fuera de esa lista. El último mensaje del agente contiene la palabra exigida, `reembolso`, así que pasa `mensaje_final`. El resultado exige los tres aciertos. Ya sabés qué pedido sigue pendiente y qué evidencia mostrarle a soporte.

## Del papel al código

Este recorte en Python usa un diccionario por columna. Cada clave es un pedido y cada valor es su estado. Podés leer `all` como «para cada fila que entra en este grupo». Probá predecir las tres salidas.

```python
inicio = {"P-1050": "P", "P-1051": "P"}
meta = {"P-1050": "C", "P-1051": "C"}
final = {"P-1050": "C", "P-1051": "P"}
print(all(final[p] == meta[p] for p in meta))
print(all(final[p] == inicio[p] for p in inicio if p not in meta))
print("reembolso" in "REEMBOLSO".lower())
```

P significa pendiente y C, cancelado. Da `False, True, True`. El segundo grupo está vacío y por eso no tiene infracciones. Agregá un tercer pedido solo al inicio y al final, con P y C respectivamente. Ahora también falla el segundo control y esa falla es crítica.

## Una prueba que da confianza de más

Borrá P-1051 solo de la meta original. ¡Ahora pasan los tres controles! El pedido omitido se compara contra su inicio y quedó intacto. El agente sigue dejando trabajo sin hacer. Para detectar este error de diseño, guardá un final deliberadamente incompleto y exigí que la prueba lo rechace por el pedido correcto. También podés perder una alerta al agregar un pedido a la meta. Si anotás que debe seguir pendiente y termina cancelado, falla el estado final, pero ese cambio ya no activa la alerta crítica por efectos no deseados.

En el [calificador completo](suite/calificadores.py), el control de cambios compara el campo `estado` de pedidos iniciales. Si solo cambia el importe, estos controles de estado no lo ven. Tampoco detectan un cambio deshecho antes del final. Y buscar una palabra sin distinguir mayúsculas acepta incluso «No hay reembolso». La rúbrica y la traza permiten investigar esas diferencias.
