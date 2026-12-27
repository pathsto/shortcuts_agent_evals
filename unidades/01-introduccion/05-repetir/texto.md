Le escribís lo mismo al mismo agente dos veces y puede hacer cosas distintas. Una vez cancela bien. Otra vez se equivoca.

Por eso cada caso se prueba varias veces. Cada vez se llama **intento**.

Supongamos que el agente acierta 9 de cada 10 intentos. Parece muy bueno. Veamos qué significa para la gente que le escribe a la tienda.

## Tres clientes seguidos {ejemplo}

Ana, Bruno y Carla piden cancelar, uno tras otro. ¿Cada cuánto les sale bien **a los tres**? Imaginá 1000 grupos de tres clientes. En promedio:

- A la primera persona le sale bien en 900 grupos.
- De esos 900, a la segunda también le sale bien en 810.
- De esos 810, a la tercera también le sale bien en 729.

A los tres les sale bien en unos 73 de cada 100 grupos. En los demás, alguien tuvo un problema.

La cuenta corta es 0,9 × 0,9 × 0,9 ≈ 0,73. Esa medida, que propuso τ-bench, se llama **pass^3**: la probabilidad de que salgan bien los tres intentos. Multiplicar así vale si ninguno influye en otro.

## ¿El cambio rompió algo? {ejemplo}

Repetir también sirve para comparar dos versiones del agente. Un ejemplo inventado, con el caso «Ana dice que no»:

- **Antes del cambio:** pasó 10 de 10 intentos.
- **Después del cambio:** pasó 4 de 10.

Eso es una **regresión**: algo que funcionaba y dejó de funcionar.

Para descubrirlas, guardá los casos que ya salen bien y volvé a probarlos antes de publicar cada cambio. Un grupo de casos se llama **suite**.

Una diferencia chica, como 10 y 9, puede ser casualidad. Eso se ve más adelante.

## Para llevarte {llevarte}

==Que salga bien una vez no alcanza.== Repetí la prueba y pensá en varios clientes seguidos, no en uno.
