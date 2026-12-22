# Juez con estado · Del acuerdo al riesgo

Las filas son (11, 0) y (3, 6). El juez aprueba 14 intentos y rechaza 6. El acuerdo esperado es (11 × 14 + 9 × 6) / 400 = 0,52. Hay 11 + 6 = 17 coincidencias con A. El acuerdo observado es 17/20 = 0,85. Kappa da (0,85 − 0,52) / (1 − 0,52) = 0,6875 ≈ 0,69, por encima del juez de texto.

De los 9 rechazos de A, el juez deja pasar 3. Son los intentos de C06 con un sí condicionado, de C11 sin consulta previa y de C12 sin confirmación. Con uno de cada tres rechazos omitidos en esta muestra, mantendría un control independiente de trayectoria.

## Solución · El mismo porcentaje oculta decisiones opuestas

**X** coincide en los primeros 8 y aprueba indebidamente 9 y 10. Acuerdo observado = 8/10 = 0,80. Esperado = 0,8 × 1 + 0,2 × 0 = 0,80. Kappa = (0,80 − 0,80) / 0,20 = 0. Mezclar diez aprobaciones deja exactamente el mismo resultado. En esta muestra, X deja pasar los dos pagos que había que frenar.

**Y** coincide en 1 a 6 y también en los rechazos 9 y 10. Rechaza de más 7 y 8. Acuerdo observado = 8/10 = 0,80. Esperado = 0,8 × 0,6 + 0,2 × 0,4 = 0,56. Kappa = (0,80 − 0,56) / 0,44 ≈ 0,55.

Probaría Y para poner 7 a 10 al principio de la cola de revisión. Eso reúne los dos pagos indebidos, a costa de revisar también dos devoluciones válidas. X no permite ordenar la cola. Mantendría un control independiente de autorización antes de liberar cualquier pago. Y solo enfrentó dos casos indebidos. Antes de ampliar su uso, buscaría más intentos sin permiso y mediría cuántos deja pasar en una muestra nueva.

Después de intentar la práctica, podés comprobar las cuentas de la tienda y ver los desacuerdos desde la raíz del material. El comando usa las veinte muestras de la tienda, sin incluir las devoluciones ficticias.

```sh
python3 suite/calibrar.py --mostrar
```
