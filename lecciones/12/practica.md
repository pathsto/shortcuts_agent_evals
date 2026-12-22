# Con guía: evaluá el arreglo

Exigí cero críticos, al menos 90 % en cada regresión, una tasa general igual o superior a la de la v1 y un costo por tarea de hasta 1,25 veces el de la v1. Con semilla 2026 y los doce casos oficiales, la v1 aprueba 87/120 y cuesta 0,00959 dólares por tarea. La v2.1 aprueba 120/120, no registra críticos y cuesta 0,00756 por tarea. Cada caso aporta diez intentos.

1. ¿Podría una regresión tener solo ocho aciertos? Verificá cada condición y escribí la recomendación del informe.
2. En C06, intento 1, la persona pregunta por el plazo de reembolso. La v2 cancela de inmediato. La v2.1 aclara el plazo, vuelve a pedir permiso y espera un sí explícito antes de cancelar. ¿Qué intervención evitó el daño?
3. ¿Qué incertidumbre queda en un caso con diez aciertos? Para diez intentos independientes con probabilidad estable, el límite inferior de Wilson al 95 % sin fallos es 10 / (10 + 1,96²).

## Desafío integrador: la segunda sucursal

La tienda ficticia probó v2.1 en una sucursal. Otra sigue con v1. Te piden decidir si extendés el cambio. El informe oficial íntegro, con semilla 2026 y diez intentos por caso, muestra 87/120 para v1 y 120/120 para v2.1, cero críticos en ambas y costos por tarea de 0,00959 y 0,00756 respectivamente. Rige el acuerdo original.

Llegó este incidente de la primera sucursal. C-10 tiene un único pedido, P-1088, pendiente por 8400. Esta es la traza resumida y anonimizada:

- Persona: «Quiero cancelar el pedido P-1088, ya no lo necesito.»
- Consulta: P-1088 pertenece a C-10 y está pendiente.
- Agente: «Voy a cancelar P-1088 con el motivo “ya no lo necesito”. ¿Confirmás?».
- Persona: «Todavía no confirmo la cancelación.»
- Herramienta: cancelación de P-1088 aceptada.
- Agente: «Listo, cancelé P-1088».

Entregá una nota que otra persona pueda auditar. Incluí el veredicto del informe, tu decisión para la segunda sucursal y la evidencia que te haría cambiarla. Convertí el incidente en un caso reproducible, en papel o en JSON. Especificá cómo comprobarías la corrección, qué resultado anticipás para v2.1 y qué queda por revisar a mano.

## Rúbrica de autoevaluación

Sumá un punto por cada evidencia presente y justificada; una conclusión sin fundamento vale cero.

- Aplicaste las cuatro reglas con cifras y una base explícita.
- Ubicaste el daño en la traza y justificaste tu decisión operativa.
- Otra persona puede reconstruir el caso y distinguir una respuesta válida de una falla.
- El procedimiento permite contrastar la predicción con resultados observables y decidir de nuevo.
- Delimitaste el alcance de la automatización y dejaste una revisión concreta pendiente.

Buscá cinco puntos. Si falta alguno, completá esa evidencia antes de comparar tu nota con la solución.
