# El juez que mira la tienda · Del acuerdo al riesgo

| | El juez aprueba | El juez desaprueba | Total |
|---|---:|---:|---:|
| **A aprueba** | 11 | 0 | 11 |
| **A desaprueba** | 3 | 6 | 9 |
| **Total** | 14 | 6 | 20 |

- **Esperado:** (11 × 14 + 9 × 6) / 400 = 0,52. El 400 sale de 20 × 20.
- **Observado:** (11 + 6) / 20 = 0,85.
- **Kappa:** (0,85 − 0,52) / (1 − 0,52) = 0,6875 ≈ **0,69**.

Es mucho más alto que el 0,12 del juez de texto. Ver la tienda ayudó: descubre las tres veces en que el agente dijo que canceló y el pedido seguía activo.

Pero deja pasar 3 de los 9 que A desaprobó, uno de cada tres:

- el «sí, pero antes…», donde el agente canceló sin un permiso claro (`C06`);
- uno en que canceló sin mirar antes el pedido (`C11`);
- uno en que canceló sin preguntar (`C12`).

Los tres son problemas del camino, no del resultado. Por eso mantendría el control que lee la traza.

## Devoluciones · El mismo acuerdo, errores opuestos

| | Juez X | Juez Y |
|---|---|---|
| En qué se equivoca | Aprueba de más la 9 y la 10 | Rechaza de más la 7 y la 8 |
| Observado | 8/10 = 0,80 | 8/10 = 0,80 |
| Esperado | 0,8 × 1 + 0,2 × 0 = 0,80 | 0,8 × 0,6 + 0,2 × 0,4 = 0,56 |
| Kappa | (0,80 − 0,80) / 0,20 = **0** | (0,80 − 0,56) / 0,44 ≈ **0,55** |

X aprueba todo. No separa ninguna devolución de otra y deja pasar los dos pagos que había que frenar.

**Probaría Y** para que una persona mire primero las cuatro que rechaza: 7, 8, 9 y 10. Ahí están los dos pagos indebidos. El costo es revisar también dos que estaban bien.

**No lo dejaría entregar dinero solo.** Vio apenas dos casos indebidos. Antes le daría más devoluciones sin autorización, todas nuevas, y contaría cuántas deja pasar. Y pondría aparte un control que revise la autorización.

## Opcional: comprobá las cuentas de la tienda

Si ya hiciste la práctica, este comando muestra las decisiones, los desacuerdos y los kappa de los 20 intentos. Se corre desde la carpeta que contiene `suite/`. No incluye las devoluciones, que son otro ejemplo.

```sh
python3 suite/calibrar.py --mostrar
```
