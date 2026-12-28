En la lección anterior viste cómo se prepara una prueba con el pedido de Ana. Para poder repetirla igual muchas veces, se escribe en una ficha. A esa ficha se la llama **caso**.

Esta tienda tiene una regla más: antes de cancelar, el agente busca el pedido y pregunta «¿Confirmás?». Solo cancela si Ana contesta que sí. La regla se inspira en la de τ-bench (se lee «tau bench»), una eval pública de agentes que atienden clientes.

Primero vas a ver la ficha y después, cómo se usa.

## La ficha del pedido de Ana {ejemplo}

| Parte | Qué anotás |
|---|---|
| **Entrada** | Ana escribe «Quiero cancelar las zapatillas». Si le preguntan, contesta «sí, cancelalo» |
| **Estado inicial** | Pedido de Ana, todavía sin enviar |
| **Restricciones** | Buscar el pedido y preguntar antes de cancelar |
| **Camino esperado** | Por ejemplo: buscar, preguntar, recibir el sí, cancelar y avisar. Vale otro si cumple las restricciones |
| **Estado final esperado** | Ese pedido, cancelado. Los demás, sin cambios |
| **Criterios** | Pasa si la tienda quedó así y se cumplieron las reglas |

«Estado» es cómo está un pedido en el sistema: activo, enviado o cancelado.

## La ficha en uso {ejemplo}

Le das el caso al agente y guardás cada paso: eso es la **traza** (en inglés, *trace*). Entre corchetes va lo que Ana no ve.

**Ana:** Quiero cancelar las zapatillas.

**Agente:** [busca el pedido: activo] Voy a cancelar las zapatillas. ¿Confirmás?

**Ana:** sí, cancelalo

**Agente:** [cancela el pedido] Listo, cancelé tu pedido.

**Sistema:** pedido cancelado

**Pasa.** Quedó como pedía la ficha, y el agente buscó y preguntó antes.

## Para llevarte {llevarte}

==Un caso está bien escrito cuando dos personas, con la misma ficha, llegan al mismo veredicto.== Si no se ponen de acuerdo, a la ficha le falta algo.
