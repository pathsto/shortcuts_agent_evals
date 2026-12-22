# Más fallas observadas, no una tasa mayor

2/12 es cerca del 16,7 % y 18/120 es el 15 %. El recuento aumentó pero la proporción observada bajó un poco. No demuestra una mejora: ni siquiera cambió la versión. Empezaría por C06 porque la v2 falla de forma crítica en los diez intentos. Con uno por caso solo hay diagnóstico; con diez y la comparación completa se rechaza la v2. Una sola falla crítica ya supera el máximo de cero.

## Cuántas observaciones hay

Hay diez simulaciones distintas, no cuarenta. El límite inferior sigue cerca del 72 %. Para el lote nuevo exigimos n / (n + 3,8416) > 0,90. Multiplicar por el denominador positivo y restar 0,90n deja 0,10n > 3,45744. Entonces n > 34,5744: hacen falta 35 intentos independientes.

Fijá los 35 antes de empezar, con estados restaurados y semillas distintas. Si aparece una falla ya no vale la fórmula simplificada. Tampoco vale agregar intentos hasta que el intervalo convenga: esa regla de parada cambia la interpretación de la cobertura. Incluso el resultado perfecto solo habla de ese caso.
