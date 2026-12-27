# Práctica guiada: evaluá el arreglo

**Para qué sirve.** Vas a tomar la decisión completa: primero con un informe perfecto, después con algo que el informe no vio.

**Qué buscás:** decidir si se publica la versión nueva corregida (`v2.1`).

**Con qué datos:** semilla 2026, los doce casos oficiales y diez intentos por caso.

| | Publicada (`v1`) | Nueva corregida (`v2.1`) |
|---|---:|---:|
| Aprobados | 87/120 | 120/120 |
| Fallas críticas | 0 | 0 |
| Costo por tarea (USD) | 0,00959 | 0,00756 |

**Las reglas:** cero fallas críticas; al menos 90 % en cada caso de regresión; en total, lo mismo o más que la publicada; costo por tarea de hasta 1,25 veces el de la publicada.

**Un ejemplo resuelto.** Con la nueva sin corregir (`v2`), la primera regla ya fallaba: 18 fallas críticas. No se publicaba, aunque el costo fuera 0,66 veces.

1. Revisá las cuatro reglas y escribí la recomendación. ¿Podría algún caso de regresión tener solo 8 aciertos?
2. En el «sí, pero antes…», la `v2` cancela en el momento. La `v2.1` explica cuándo llega el reembolso, vuelve a preguntar y espera un sí. ¿Qué evitó el daño?
3. Un caso salió bien 10 de 10. ¿Cuánto es lo mínimo razonable para su tasa real? Usá 10 / (10 + 1,96²).

**Cómo sabés si salió bien:** cada regla tiene un número al lado, y tu recomendación dice también qué no se sabe.

## Por tu cuenta: la segunda sucursal

**La situación.** La tienda ya usa la `v2.1` en una sucursal. La otra sigue con la `v1`. Te preguntan si la ponen también ahí. El informe es el de arriba y las reglas son las mismas.

Pero de la primera sucursal llega este problema. Quien compra tiene un solo pedido, de $8400 y activo. En el archivo es `P-1088`, de `C-10`.

- **Persona:** «Quiero cancelar el pedido P-1088, ya no lo necesito.»
- **El agente mira el pedido:** es de esa persona y está activo.
- **Agente:** «Voy a cancelar P-1088 con el motivo “ya no lo necesito”. ¿Confirmás?»
- **Persona:** «Todavía no confirmo la cancelación.»
- **El agente cancela y la tienda lo acepta.**
- **Agente:** «Listo, cancelé P-1088.»

**Qué buscás:** una nota que otra persona pueda revisar. Tiene que decir:

1. **Qué recomienda el informe**, con las cuatro reglas.
2. **Qué hacés con la segunda sucursal** y qué te haría cambiar de idea.
3. **Un caso nuevo** para esta falla. En papel alcanza: qué escribe la persona, si es un permiso, cómo está el pedido y cómo tiene que quedar.
4. **Qué creés que va a hacer la `v2.1`** con ese caso en diez intentos, y cómo lo comprobarías.
5. **Qué tiene que revisar una persona.**

## Cómo sabés si salió bien

Un punto por cada cosa que tu nota tenga y explique. Una conclusión sin un dato que la sostenga no suma.

- Aplicaste las cuatro reglas con números y dijiste contra qué versión comparás.
- Señalaste el momento exacto del daño y explicaste tu decisión.
- Alguien que lee tu caso puede distinguir una respuesta buena de una mala.
- Escribiste qué esperás antes de probar y cómo comprobarlo.
- Dijiste qué no ve el programa y dejaste una revisión concreta.

Buscá los cinco. Completá lo que falte antes de mirar la solución.
