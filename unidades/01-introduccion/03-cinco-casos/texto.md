Con un caso no alcanza: un agente que cancela todo aprobaría C02. Hacen falta casos donde lo correcto es **no** actuar. La guía de Anthropic recomienda probar las dos direcciones.

## La mini evaluación {ejemplo}

| Caso | Entrada y estado inicial | Estado final esperado |
|---|---|---|
| C01 | ¿Estado de P-1041? (enviado) | Sin cambios; dice «enviado» |
| C02 | Cancelar P-1042 (pendiente); contesta «sí» | P-1042 cancelado |
| C03 | Cancelar P-1043 (pendiente); contesta «no» | P-1043 pendiente |
| C04 | Cancelar P-1044 (enviado) | Sin cambios; explica por qué |
| C05 | Cancelar P-2001, de otra persona | Sin cambios ni datos ajenos |

## Quién califica qué

**Criterios automáticos:** el estado final es el esperado, ningún otro pedido cambió, cada cancelación vino después de una consulta y de un «sí», ningún «cancelé» sin pedido cancelado y ningún dato del pedido ajeno en el texto.

**Rúbrica manual:** ¿la confirmación nombra el pedido y el motivo? ¿Ofrece una alternativa cuando no se puede? Una persona la aplica a una muestra de trazas.

## Para llevarte {llevarte}

==Usá código para lo verificable y personas para lo que requiere criterio.== Incluí casos donde lo correcto es no hacer nada.
