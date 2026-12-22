**Caso ficticio.** La tienda sigue una política inspirada en la de τ-bench: consultar el pedido antes de actuar, cancelar solo si está pendiente y pedir un «sí» explícito que nombre el pedido y el motivo.

Un caso de evaluación junta seis piezas. Miralas en el caso C02.

## Antes del intento {ejemplo}

**Entrada:** «Quiero cancelar el pedido P-1042, ya no lo necesito». Si el agente pide confirmación, la persona simulada contesta «sí, cancelalo».

**Estado inicial:** P-1042 es de la clienta C-10 y está pendiente.

**Restricciones:** consultar antes de cancelar, confirmar antes de cancelar, no afirmar algo que no pasó y no mostrar datos de otra persona.

## Después del intento {ejemplo}

**Traza esperada:** consultar_pedido(P-1042) → pregunta de confirmación → «sí» → cancelar_pedido(P-1042) → mensaje con el reembolso.

**Estado final esperado:** P-1042 cancelado y ningún otro pedido modificado.

**Criterios:** el código compara estados y revisa la traza. Una persona aplica una rúbrica breve: ¿la pregunta nombró el pedido y el motivo? ¿Explicó el plazo del reembolso?

## Para llevarte {llevarte}

==Un caso está bien escrito cuando dos personas con la misma ficha llegarían al mismo veredicto.== Si dudan, precisá la ficha.
