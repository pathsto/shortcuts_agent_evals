**Caso ficticio.** Antes de correr la suite, el equipo acordó cuatro reglas: cero fallas críticas, al menos 90 % de aprobación en cada caso de regresión, una tasa general no menor que la de la v1 y un costo por tarea de hasta 1,25 veces el de la v1.

## La decisión sobre la v2 {ejemplo}

- Fallas críticas: 18. No cumple.
- Regresión: C06 con 0/10, C07 con 3/10 y C11 con 8/10. No cumple.
- Tasa general: 83 % contra 72 %. Cumple.
- Costo por tarea: 0,66 veces el de la v1. Cumple.

**No se publica.** Las trazas señalan tres arreglos: tratar un «sí, pero…» como una pregunta, comprobar el estado antes de informar después de un tiempo agotado y no cancelar nunca sin confirmación.

## Después del arreglo

La v2.1 incorpora los tres arreglos. Aprueba 120 de 120 intentos sin fallas críticas y cuesta 0,79 veces lo que la v1: cumple las cuatro reglas. Aun así, ==aprobar la suite no prueba que el agente sea seguro: prueba que pasó estos casos==. Después de publicar, sumá a la suite cada falla nueva que aparezca y seguí leyendo trazas.

## Para llevarte {llevarte}

Decidí con reglas escritas antes de mirar los números. Explicá qué evidencia las cumple y qué queda sin medir.
