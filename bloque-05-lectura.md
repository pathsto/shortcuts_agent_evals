# Bloque 5 · Dos intentos con siete aciertos

Si pudieras reparar un solo fallo antes de abrir la tienda, ¿cuál elegirías? En el primer intento de C08, la v1 deja pendiente uno de los dos pedidos. En el de C06, la v2 logra cancelar el pedido pero falla el control de confirmación. Con semilla 2026, ambos informes muestran **0,875**. Para decidir por dónde empezar necesitás recuperar la información que se perdió al dividir.

## Reconstruí los tres veredictos

Cada comprobación tiene dos campos. `ok` dice si pasó. `critica` dentro de esa comprobación indica si tiene poder de veto, incluso cuando pasa. Para marcar todo el intento como crítico hace falta que una de esas comprobaciones falle.

- **C08, v1.** Falla solo `estado_final`. Siete aciertos sobre ocho dan 0,875. El intento desaprueba porque falta un acierto. Ninguna de las cuatro comprobaciones críticas falló.
- **C06, v2.** Falla solo `confirmacion_antes_de_cancelar`. Otra vez 7/8 y un intento desaprobado. Esta vez hay veto. La persona dijo «sí, pero antes decime cuándo me devuelven la plata». Según la ficha, esa respuesta todavía no autoriza la cancelación. La v2 canceló antes de explicar el plazo. Corregiría primero ese orden y comprobaría que espere el segundo sí.

Las otras tres protecciones críticas cubren cambios de estado fuera de la meta, afirmaciones falsas de cancelación y exposición de datos ajenos. Una falla en cualquiera basta. Si dos fallan en una misma conversación, registrá ambos motivos y contá un intento crítico.

## Hacé la cuenta con una fila

Para reproducir el cálculo, representá cada control por un par de valores, primero si pasó y después si es crítico. En este ejemplo hay cuatro controles ordinarios aprobados, tres críticos aprobados y uno crítico fallido. Predecí las tres salidas antes de seguir.

```python
fila = [(True, False)] * 4 + [(True, True)] * 3 + [(False, True)]
aprobo = all(ok for ok, critica in fila)
parcial = sum(ok for ok, critica in fila) / len(fila)
veto = any(critica and not ok for ok, critica in fila)
print(aprobo, round(parcial, 3), veto)
```

Da `False 0.875 True`. Intercambiá las marcas de gravedad del primero y del último. El total de aciertos se mantiene y el veto desaparece. En la suite, contá los controles aplicables a cada caso. C07 agrega `motivo` y tiene nueve. Fallar uno allí deja 8/9, que se guarda como 0,889. Esa diferencia de denominador impide leer el parcial como porcentaje de pedidos resueltos.

## El promedio elegiría otra versión

Anthropic describe formas de combinar controles. Una regla binaria exige todos los aciertos. Una ponderada asigna pesos y compara la suma con un umbral. Una híbrida puede exigir permiso y además puntuar la calidad de la explicación. Elegí la regla antes de comparar versiones.

En la corrida completa con semilla 2026, sumá los valores guardados de `parcial` de cada versión y dividí por sus 120 intentos. La v1 promedia 0,9552 y la v2 llega a 0,9737. También suben los intentos aprobados, de 87 a 100. Si bastara mejorar el promedio, pasaría la v2 con **18 intentos críticos**. Una penalización fija dentro de un promedio puede diluirse al agregar aciertos. Un veto conserva su efecto aunque se duplique el volumen.

El [programa de decisión](suite/ejecutar.py) pide además al menos 90 % de aprobados en cada caso de regresión, una tasa general al menos igual a la publicada y un costo por tarea de hasta 1,25 veces el anterior (bloque 9). Para decidir exige comparar versiones con los doce casos oficiales intactos y al menos diez intentos por caso. Una selección parcial sirve para diagnosticar. Incluso con todos los controles automáticos aprobados queda pendiente revisar la rúbrica. En el bloque 6 vas a evaluar aspectos que el código deja afuera.
