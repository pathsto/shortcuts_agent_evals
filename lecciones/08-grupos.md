# Tres intentos, dos promesas

**Para qué sirve.** Un agente no hace siempre lo mismo. Si acierta algunas veces y otras no, hay que decidir qué cuenta como «funciona». Hay dos medidas para eso, y pueden dar resultados muy distintos.

## El ejemplo: el timeout de Ana, diez veces

Ana confirma que quiere cancelar y la tienda no contesta a tiempo. Repetimos esa prueba diez veces con la versión nueva del agente (`v2`). Cada vez se llama **intento** y usa una tienda recién creada.

- En 3 intentos hace lo correcto.
- En 7 dice que canceló y el pedido sigue activo. Es una falla crítica.

En los archivos, este caso es `C07`.

Imaginá diez tarjetas: tres dicen «bien» y siete dicen «mal». Sacás tres, sin devolverlas. ¿Cuándo ganás?

- **Si alcanza con una buena**, la medida es **pass@3**. Sirve cuando alguien puede revisar las tres propuestas y usar solo la mejor.
- **Si las tres tienen que ser buenas**, la medida es **pass^3**. Sirve cuando cada intento es una persona distinta. Que a Bruno le salga bien no arregla lo de Ana.

El 3 es la cantidad de intentos. Si no sabés cuántos van a ser, se escribe **pass@k** y **pass^k**: la k ocupa el lugar del número.

## Un ejemplo resuelto: contar los tríos

**¿Cuántos tríos hay?** Para la primera tarjeta tenés 10 opciones, para la segunda 9 y para la tercera 8. Cada trío aparece en seis órdenes distintos, así que dividís por 6: 10 × 9 × 8 / 6 = **120 tríos**.

**¿En cuántos hay al menos una buena?** Es más fácil contar los que no tienen ninguna. Salen solo de las siete malas: 7 × 6 × 5 / 6 = 35. Quedan 120 − 35 = 85.

**¿En cuántos son buenas las tres?** Hay solo tres buenas, así que hay un único trío.

| Medida | Cuenta | Resultado |
|---|---:|---:|
| pass@3 | 85/120 | Cerca del 71 % |
| pass^3 | 1/120 | Menos del 1 % |

Es el mismo agente y son los mismos diez intentos. **Para atender personas mirá pass^3.**

## La fórmula, si la necesitás

Podés saltearla. `n` es la cantidad de intentos, `c` los que salieron bien y `k` el tamaño del grupo. `C(n, k)` quiere decir «cuántos grupos distintos de k podés armar con n». Si no hay suficientes, es cero.

```text
pass@k = 1 − C(n − c, k) / C(n, k)
pass^k = C(c, k) / C(n, k)
```

Con k = 1 las dos dan 3/10, que es el porcentaje de siempre.

En el bloque 1 multiplicamos 0,9 tres veces. Acá, 0,3 × 0,3 × 0,3 daría 0,027, y no 1/120. Esa cuenta supone que conocés la probabilidad del agente. Acá solo tenemos diez intentos y contamos los tríos que salen de ellos.

## Cuidado con anunciar el mejor resultado

Si sacás las diez tarjetas, seguro hay alguna buena: pass@10 es 100 %. Anunciar «100 % de éxito» escondería siete fallas críticas. Y si el agente ya canceló o ya le mintió a Ana, elegir la mejor respuesta después no sirve.

Si hay menos aciertos que k, pass^k da cero. Eso habla de estos diez intentos. No prueba que el agente nunca pueda acertar tres veces seguidas.

¿Alcanza con diez intentos? Es la [próxima lectura](#c-02).
