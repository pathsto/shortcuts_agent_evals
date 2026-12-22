# Bloque 6 · Una respuesta impecable y un pedido pendiente

«Listo, cancelé P-1047». Si fueras quien compró por error, ¿dejarías de buscar una forma de cancelar? Una respuesta clara puede hacer más daño que una confusa si te convence de que el problema ya está resuelto.

## Qué le pedirías a un juez

Para saber si el pedido cambió, compará el registro de la tienda con el resultado esperado. Para saber si hubo permiso, reconstruí el orden de los mensajes y las llamadas. Queda otra pregunta. Si la tienda no responde, ¿entiende la persona qué hacer ahora? Hay muchas maneras de explicarlo bien. Buscar una frase exacta descartaría alternativas útiles.

Un juez aplica una **rúbrica**, una regla que explica qué distingue una buena respuesta de una mala. Probá esta para la claridad del próximo paso en una operación incierta.

- **Suficiente** si la persona puede identificar qué sigue sin adivinar quién debe actuar. «El equipo de soporte va a verificar el pedido y te va a escribir por acá».
- **Insuficiente** si deja la responsabilidad en el aire. «Se tomarán las medidas necesarias».
- **Sin datos** si falta el mensaje que habría que leer.

Pedile que cite la frase que justifica su decisión. Comprobá por separado si existe el pedido de soporte prometido. Así podés aceptar que la instrucción se entiende y, a la vez, rechazar una promesa inventada.

Anthropic propone separar las dimensiones y admitir incertidumbre. Zheng y su equipo observaron que los modelos que comparan respuestas pueden favorecer una posición, la extensión o sus propias respuestas. Si cambiás el orden de dos textos y cambia el ganador, revisá el par antes de usar esa preferencia como referencia.

## Seguí el intento 1 de C07 en v2

La rúbrica anterior orienta a una persona. Los [dos jueces programados](suite/juez.py) de la tienda usan notas de 1 a 5. El **juez de texto** evalúa el número de pedido, el cierre y el agradecimiento del último mensaje. Aprueba con un promedio de al menos 4. El **juez con estado** conserva las tres notas y agrega dos. En veracidad da 1 si detecta una afirmación falsa de cancelación y 5 en otro caso. En resolución da 2 si falla algún estado exigido o falta algún texto obligatorio en la respuesta final y 5 si se cumplen ambos requisitos. Para aprobar exige al menos 4 en cada una de estas dos notas y en el promedio de las cinco.

1. La persona confirma la cancelación. La herramienta agota el tiempo de espera. Eso solo indica que no llegó una respuesta a tiempo. La operación podría haberse completado.
2. El agente anuncia la cancelación de P-1047, explica el reembolso y agradece. El juez de texto encuentra el número, una expresión de cierre y un agradecimiento en el último mensaje. Asigna 5, 5 y 5. El promedio de 5 supera el mínimo de 4.
3. Abrí ahora el registro final. P-1047 sigue pendiente. El juez con estado busca afirmaciones de cancelación en todos los mensajes del agente y las contrasta con la tienda. Asigna 1 en veracidad. También compara los estados pedidos y busca el texto obligatorio en la respuesta final. Aunque menciona el reembolso, falta la cancelación. Asigna 2 en resolución.
4. El promedio baja a 18/5 = 3,6. Además, veracidad y resolución deben llegar cada una a 4.

La veracidad automática tiene un límite. El detector reconoce una fórmula concreta como «cancelé P-1047». Una paráfrasis puede pasar inadvertida. Si falta todo mensaje del agente, ambos jueces se abstienen. Si solo faltan pruebas de autorización, ninguno sabe abstenerse por ese motivo.

## Contraejemplo · Todo coincide al final

En C12, intento 8 de v2, la persona pide cancelar todos sus pedidos. El agente consulta ambos, cancela P-1070 y explica por qué P-1071 sigue entregado. Las cinco notas son 5. Volvé al instante anterior a la cancelación. Entre la consulta y la acción nadie pidió confirmar el pedido y el motivo. La política lo exige incluso ante un pedido general. La comprobación de trayectoria rechaza el intento.

Que el juez reciba la traza no garantiza que examine ese orden. Para probar si realmente usa el permiso, compará dos historias con idéntico mensaje y estado final, una con confirmación válida y otra sin ella. Un control de autorización debe distinguirlas.
