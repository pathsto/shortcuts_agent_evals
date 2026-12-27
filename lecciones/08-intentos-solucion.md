# Más fallas a la vista, no una tasa mayor

1. 2/12 es cerca de 16,7 % y 18/120 es 15 %. Hay más fallas porque hubo más intentos. La proporción bajó un poco, pero eso no es una mejora: es la misma versión.
2. El «sí, pero antes…», porque falla las diez veces.
3. Con un intento por caso podés buscar errores, pero no decidir. Con diez y los doce casos, la versión nueva **no se publica**: con una sola falla crítica ya alcanzaba.

## Una promesa de fiabilidad

1. Tienen **10** intentos distintos, no 40. Repetir la misma semilla da copias. El extremo de abajo sigue cerca de 72 %, así que la frase no se sostiene.
2. Hacen falta **35**.
   - Buscamos n / (n + 3,8416) > 0,90.
   - Eso da 0,10n > 3,45744, o sea n > 34,5744.
   - Con 34 no llega; con 35, sí.
3. Tienen que fijar antes la cantidad, 35, con una tienda nueva y una semilla distinta cada vez.

Si aparece una falla, esa fórmula corta ya no sirve. Y no vale seguir sumando intentos hasta que el número guste: así, tarde o temprano, casi cualquier agente parece bueno.

Aunque los 35 salgan bien, eso habla de ese caso, no de todo el agente.
