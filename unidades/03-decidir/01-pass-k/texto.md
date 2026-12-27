**Para qué sirve.** El mismo agente puede resolver bien un pedido hoy y mal mañana. Por eso cada caso se repite varias veces. Cada repetición es un **intento**. Ahora hay que resumirlos en un número que no engañe.

## El pedido de Ana, diez veces {ejemplo}

Repetimos diez veces el caso del timeout, cuando la tienda no contesta a tiempo. La versión nueva lo hace bien en 3 y falla en 7. Si elegís tres intentos cualesquiera de esos diez:

- **¿Al menos uno salió bien?** Pasa en el 71 % de los grupos de tres. Se escribe **pass@3**.
- **¿Los tres salieron bien?** Pasa en menos del 1 %. Se escribe **pass^3**.

Son los mismos intentos y dan dos números muy distintos. Más abajo hacemos la cuenta paso a paso.

## Cuál usar

**pass@k** sirve si alguien prueba varias respuestas y se queda con una buena, como con varias versiones de un programa. La k es cuántos intentos mirás.

**pass^k** sirve si cada intento le toca a una persona distinta. A Ana no la ayuda que a otro cliente le haya ido bien. ==En atención al cliente mirá pass^k: que salga bien todas las veces.==

## Para llevarte {llevarte}

Antes de elegir el número, preguntate quién sufre el intento que sale mal.
