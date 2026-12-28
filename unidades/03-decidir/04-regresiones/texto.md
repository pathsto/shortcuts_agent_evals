**Para qué sirve.** La versión nueva aprueba un poco menos en un caso. ¿Empeoró o fue mala suerte? Acá vas a separar las dos cosas. Si algo que funcionaba dejó de funcionar, se llama **regresión**.

## De 10 a 8 aciertos {ejemplo}

Una persona pide cancelar algo que compró por error. La versión publicada (v1) lo hace bien 10 de 10 veces. La nueva (v2), 8 de 10.

Con tan pocos intentos, una diferencia así aparece seguido por azar. La **prueba de Fisher** lo mide: si las dos versiones fueran iguales, verías una diferencia como esta, o mayor, cerca del 47 % de las veces. No alcanza para decir que empeoró.

Con el pedido de Ana es distinto: 10 de 10 contra 3 de 10. Ahí la caída es clara.

## Leé cómo falló

En esos dos intentos, la v2 canceló sin mirar antes el pedido. La v1 también lo hacía a veces, en otros casos. No es un error nuevo.

Al repetir 50 veces aparece otra cosa: en un intento, la v2 canceló **sin preguntar**. La v1 nunca había cancelado sin permiso. ==Compará qué hizo mal cada versión, no solo cuántas veces falló.==

## Para llevarte {llevarte}

Ante una caída, preguntá dos cosas: ¿puede ser azar? ¿El error es nuevo? Para la segunda, leé las trazas, el registro de lo que hizo el agente.
