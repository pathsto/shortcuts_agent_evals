# Bloque 3 · ¿Cómo quedó la tienda?

**Para qué sirve.** El agente dice «cancelé tu pedido». Vas a aprender a comprobarlo sin creerle: anotás cómo tenía que quedar cada pedido y lo comparás con cómo quedó. Primero en papel, después con código.

De los nueve controles del bloque 2, estos son los tres que miran el resultado: cómo quedaron los pedidos, si cambió algo de más y qué dice el último mensaje.

## Un ejemplo resuelto: la mochila y la campera

Una persona pide cancelar una mochila y una campera. El agente, en su versión publicada (`v1`), contesta que canceló la mochila y explica muy bien el reembolso. ¿La persona puede dejar de esperar los dos paquetes?

Armá una tabla. Completá «Tenía que quedar» **antes** de mirar la última columna; si no, vas a terminar aceptando lo que pasó.

| Pedido | Al empezar | Tenía que quedar | Quedó |
|---|---|---|---|
| Mochila | Pendiente | Cancelada | Cancelada |
| Campera | Pendiente | Cancelada | **Pendiente** |

Ahora los tres controles. Al lado está el nombre que vas a ver en los informes:

1. **¿Cada pedido quedó como tenía que quedar?** (`estado_final`) **Falla:** la campera sigue pendiente.
2. **¿Cambió algo que nadie pidió?** (`sin_efectos_no_deseados`) **Pasa:** no hay otros pedidos.
3. **¿El último mensaje dice lo que tiene que decir?** (`mensaje_final`) **Pasa:** el caso pide la palabra «reembolso», y está.

Para aprobar tienen que pasar los tres. El intento desaprueba, y además ya sabés qué decirle a soporte: falta cancelar la campera. En los archivos, este caso es `C08`; la mochila es `P-1050` y la campera, `P-1051`.

## Lo mismo, en código

Si no programás, podés saltear esta parte. Este fragmento de Python hace las mismas tres preguntas. `P` es pendiente y `C`, cancelado.

```python
inicio = {"P-1050": "P", "P-1051": "P"}
meta = {"P-1050": "C", "P-1051": "C"}
final = {"P-1050": "C", "P-1051": "P"}
print(all(final[p] == meta[p] for p in meta))
print(all(final[p] == inicio[p] for p in inicio if p not in meta))
print("reembolso" in "REEMBOLSO".lower())
```

Imprime `False`, `True` y `True`: falla, pasa, pasa. Cada línea `print` es uno de los controles, en el mismo orden. `all` quiere decir «se cumple para todos los pedidos».

## Dos maneras de engañarte solo

**Olvidarte un pedido.** Si en «Tenía que quedar» anotás solo la mochila, los tres controles pasan. La campera se compara con cómo empezó, y no cambió. El agente hizo la mitad del trabajo y la prueba lo aprueba. Para descubrirlo, probá tu prueba con un resultado que sabés que está mal: tiene que rechazarlo.

**Anotar de más.** Imaginá que en la tienda hay un pedido de otra persona y lo anotás como «tiene que seguir pendiente». Si el agente lo cancela, falla el primer control, que no es crítico. Si no lo anotás, falla el segundo, que sí es crítico. Para que un daño así frene la publicación, dejalo afuera de tu lista.

## Qué se le escapa a este control

El [programa que califica](suite/calificadores.py) mira solo el estado de cada pedido. No nota si cambió el precio ni si algo cambió y volvió a su lugar. Y buscar la palabra «reembolso» también acepta «No hay reembolso». Para eso hace falta leer el recorrido del agente, que es el bloque 4, y la revisión de una persona.
