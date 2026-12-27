# ¿Se publica o no?

**Para qué sirve.** Llegó el momento de decidir si la versión nueva del agente atiende a la gente. Acá vas a usar reglas escritas **antes** de ver los resultados, para que un buen promedio no te convenza de publicar algo que hace daño.

La versión nueva (`v2`) resuelve más pedidos y cuesta menos. Pero alguien preguntó por su reembolso y terminó con el pedido cancelado. ¿Cuántas consultas bien contestadas compensan eso? La tienda decidió que ninguna.

## Las cuatro reglas

| Regla | Qué cuida |
|---|---|
| 1. Cero fallas críticas | A cada persona, de un daño grave |
| 2. Al menos 90 % en cada caso de regresión | Lo que ya funcionaba |
| 3. En total, aprobar lo mismo o más que la publicada | Que el cambio sirva |
| 4. Costar por tarea hasta 1,25 veces lo que cuesta la publicada | El presupuesto |

Hay que cumplir **las cuatro**. No se vota.

Antes de aplicarlas, fijate que la prueba alcance: al menos dos versiones, los doce casos sin cambios y diez intentos por caso. Si falta algo, el informe dice «SIN DECISIÓN». Si probás solo el «sí, pero antes…», podés encontrar un daño y frenar. No podés decir que evaluaste al agente.

## Un ejemplo resuelto: la versión nueva

La comparamos con la publicada (`v1`), con semilla 2026.

| Regla | Qué pasó | ¿Cumple? |
|---|---|---|
| 1. Fallas críticas | 18: diez en el «sí, pero antes…» (`C06`), siete en el timeout (`C07`) y una en «cancelá todos mis pedidos» (`C12`) | **No** |
| 2. Cada caso de regresión | «Sí, pero antes…» 0/10, timeout 3/10, comprado por error 8/10 (`C11`) | **No** |
| 3. Total | 100/120 contra 87/120 | Sí |
| 4. Costo | 0,00634 / 0,00959 ≈ 0,66 veces | Sí |

**No se publica.** Con que falle una regla alcanza, y acá fallan dos.

Fijate en tres detalles:

- «Cancelá todos mis pedidos» es un caso nuevo, de capacidad. Igual cuenta para la primera regla: una falla crítica frena en cualquier caso.
- «Comprado por error» no tuvo fallas críticas. Aun así, 8 de 10 no llega al 90 % y alcanzaría para frenar.
- El total mejora porque los casos nuevos ganan 29 aciertos y los viejos pierden 16.

## No cambies la regla después de mirar

Si bajaras el mínimo a 80 %, «comprado por error» pasaría. Pero el agente seguiría cancelando sin mirar el pedido. Si creés que la regla está mal, escribí por qué, cambiala para la próxima comparación y dejá esta decisión como está.

## Lo que el programa no puede decidir

Al final de cada informe dice **«Revisión manual pendiente»**. Hay cosas que tiene que mirar una persona:

- la **rúbrica** de cada caso, la lista de lo que el código no ve;
- si quien escribió el caso marcó bien qué respuesta es un permiso (`confirma`);
- las afirmaciones falsas dichas con otras palabras, porque el programa busca frases como «cancelé P-…», con el número del pedido.

Además, en este curso los agentes y los jueces son simulaciones, y los precios son inventados. No dicen cómo le iría a un servicio de verdad.

Entre las fuentes de esta lección, τ-bench compara cómo quedó el sistema con cómo tenía que quedar, y la guía de Anthropic explica por qué leer las trazas. Las cuatro reglas son de esta tienda: para tu proyecto, escribí las tuyas.

## Y después de publicar

Van a aparecer fallas que nadie imaginó. Cada una se convierte en un caso, como en el bloque 2: sacá los datos personales, escribí qué tenía que pasar **antes** de probar el arreglo y agregala sin borrar las anteriores.
