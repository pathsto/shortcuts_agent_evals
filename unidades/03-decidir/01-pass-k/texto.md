Con varios intentos por caso, pass@k y pass^k se estiman con combinaciones. Si de n intentos salieron bien c:

- pass@k = 1 − C(n − c, k) / C(n, k), de Chen y otros (2021).
- pass^k = C(c, k) / C(n, k), de τ-bench (2024).

C(n, k) = n! / (k! × (n − k)!) es la cantidad de maneras de elegir k intentos entre n. Por ejemplo, C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120. Si k es mayor que c, C(c, k) = 0.

## C07 en la v2 {ejemplo}

La v2 aprueba 3 de 10 intentos de C07.

pass@3 = 1 − C(7, 3) / C(10, 3) = 1 − 35/120 ≈ 0,71.

pass^3 = C(3, 3) / C(10, 3) = 1/120 ≈ 0,008.

La misma versión parece aceptable si alcanza con que salga bien un intento, y pésima si cada persona necesita que salga bien el suyo.

## Cuál usar

En atención al cliente, cada conversación es otra persona: ==pass^k mide la promesa de que funcione cada vez==. pass@k sirve cuando alguien elige entre varios intentos, como al generar código. La guía de Anthropic muestra que, a medida que crece k, pass@k sube y pass^k baja.

## Para llevarte {llevarte}

Elegí la métrica según quién paga el intento fallido.
