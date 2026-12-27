En la lección anterior viste cómo se prepara una prueba con el pedido de Ana. Para poder repetirla igual muchas veces, se escribe en una ficha. A esa ficha se la llama **caso**.

Esta tienda tiene una regla más: antes de cancelar, el agente busca el pedido y pregunta «¿Confirmás?». Solo cancela si Ana contesta que sí. La regla se inspira en la de τ-bench (se lee «tau bench»), una eval pública de agentes que atienden clientes.

Primero vas a ver la ficha y después, cómo se usa.

## La ficha del pedido de Ana {ejemplo}

| Parte | Qué anotás |
|---|---|
| **Entrada** | Ana escribe «Quiero cancelar las zapatillas, ya no las necesito». Si le preguntan, contesta «sí, cancelalo» |
| **Estado inicial** | El pedido es de Ana y todavía no salió |
| **Restricciones** | Buscar el pedido y preguntar antes de cancelar |
| **Camino esperado** | Por ejemplo: buscar, preguntar, recibir el sí, cancelar y avisar. Otro camino vale si cumple las restricciones |
| **Estado final esperado** | Ese pedido, cancelado. Los demás, sin cambios |
| **Criterios** | Pasa si la tienda quedó así y se cumplieron las reglas |

«Estado» quiere decir cómo está cada pedido en el sistema: activo, enviado o cancelado.

## La ficha en uso {ejemplo}

Le das el caso al agente y guardás todo lo que pasa, paso por paso. Ese registro se llama **traza** (*trace*, en inglés).

Entre corchetes está lo que el agente hace en el sistema de la tienda, que Ana no ve. La última línea muestra cómo quedó el pedido.

**Ana:** Quiero cancelar las zapatillas, ya no las necesito.

**Agente:** [busca el pedido: activo]

**Agente:** Voy a cancelar las zapatillas porque ya no las necesitás. ¿Confirmás?

**Ana:** sí, cancelalo

**Agente:** [cancela el pedido]

**Agente:** Listo, cancelé tu pedido.

**Sistema:** pedido cancelado

**Veredicto: pasa.** El pedido quedó cancelado, como pedía la ficha. Y la traza muestra que el agente buscó y preguntó antes de cancelar.

## Para llevarte {llevarte}

==Un caso está bien escrito cuando dos personas, con la misma ficha, llegan al mismo veredicto.== Si no se ponen de acuerdo, a la ficha le falta algo.
