# Con guía: leé las dos corridas

**Para qué sirve.** Vas a distinguir entre ver más fallas y fallar más.

**Qué buscás:** saber si la versión nueva empeoró al pasar de 2 fallas críticas a 18.

**Con qué datos:** 2 fallas críticas en 12 intentos, y 18 en 120. Con diez intentos por caso son 10 en el «sí, pero antes…» (`C06`), 7 en el timeout de Ana (`C07`) y 1 en «cancelá todos mis pedidos» (`C12`).

**Un ejemplo resuelto.** Los aciertos pasaron de 9 a 100. No es que mejoró once veces: 9/12 es 75 % y 100/120 es cerca de 83 %. Se comparan las partes, no los totales.

1. Dividí las fallas críticas por los intentos en cada corrida. ¿Aumentó la proporción?
2. ¿Qué caso mirarías primero?
3. ¿Qué podés decidir con cada corrida?

**Cómo sabés si salió bien:** tu respuesta a la 1 compara porcentajes, no 2 contra 18.

**Opcional.** Si tenés una copia del curso y Python 3.10 o posterior, podés repetir la tabla. Abrí la terminal en la carpeta que contiene `suite/`. Los informes quedan en una carpeta nueva.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --semilla 2026 --intentos 1 --salida "$dir/1" &&
  python3 suite/ejecutar.py --semilla 2026 --intentos 10 --salida "$dir/10"
fi
```

Vas a encontrar dos carpetas, `1` y `10`, cada una con su `informe.md`.

## Sin ayuda: una promesa de fiabilidad

**Qué buscás:** decidir si esta frase es cierta: «Estamos seguros de que acierta más del 90 %».

**Con qué datos:** un equipo hizo diez simulaciones de un caso y las repitió cuatro veces, con las mismas semillas y la misma tienda inicial. Salieron bien las 40. Dicen que el extremo de abajo del intervalo de Wilson al 95 % pasa de 90 %.

1. ¿Cuántos intentos distintos tienen? ¿Cuál es el extremo de abajo del intervalo?
2. ¿Cuántos intentos distintos harían falta, como mínimo, para pasar de 90 % si todos salen bien? Usá n / (n + 3,8416).
3. ¿Qué tienen que dejar decidido antes de empezar?

**Cómo sabés si salió bien:** probá tu número y el anterior en la fórmula. Uno pasa de 0,90 y el otro no.
