Con un solo intento por caso, la v1 y la v2 empatan: 9 de 12 cada una. Con 10 intentos por caso, la v2 muestra 18 fallas críticas. ¿Cuántos intentos hacen falta?

## Lo que cambia con n {ejemplo}

Con 10 de 10 aprobados, el intervalo de Wilson al 95 % va de 72 % a 100 %. Con 8 de 10, de 49 % a 94 %. El intervalo reúne las tasas compatibles con lo observado; no es un 95 % de probabilidad de que la tasa de esa versión esté ahí. Diez intentos detectan fallas frecuentes, pero no prueban que no haya fallas raras: un defecto que aparece una vez cada 50 intentos puede pasar inadvertido.

Inspect, la herramienta del Instituto de Seguridad de IA del Reino Unido, llama *epochs* a estas repeticiones y permite resumirlas con pass@k o pass^k.

## Intentos independientes

Cada intento arranca de un estado limpio. Si un intento deja un pedido cancelado y el siguiente lo encuentra así, las fallas se contagian y los intentos dejan de ser independientes. ==Aislá cada intento y fijá la semilla para poder repetir el experimento.== En la suite, cada intento crea una tienda nueva a partir del caso.

## Para llevarte {llevarte}

Más intentos achican la incertidumbre, pero no la eliminan. Informá el intervalo, no solo la tasa.
