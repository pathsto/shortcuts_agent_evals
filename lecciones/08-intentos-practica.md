# Con guía: leé las dos corridas

Usá la tabla anterior. Para cada fila dividí las fallas críticas de la v2 por sus intentos totales. ¿Aumentó la proporción cuando el recuento pasó de 2 a 18? Anotá qué caso investigarías primero y qué decisión permite cada corrida.

Si tenés el material y Python 3.10 o posterior, podés reproducir la tabla desde la raíz del material. Los informes quedan en carpetas nuevas, fuera de los resultados de referencia.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --semilla 2026 --intentos 1 --salida "$dir/1" &&
  python3 suite/ejecutar.py --semilla 2026 --intentos 10 --salida "$dir/10"
fi
```

## Sin ayuda: una promesa de fiabilidad

Un equipo repite cuatro veces el mismo lote de diez simulaciones de un caso, con idénticas semillas y estados iniciales. Todo aprueba. Quiere afirmar que el límite inferior de Wilson al 95 % supera el 90 %. Auditá la afirmación. Diseñá de antemano un lote nuevo con el menor número de intentos que permita superar ese umbral si todos aprueban.
