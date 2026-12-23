# Con guía: dos formas de fallar en C11

Al restar los fallos quedan 48/50 para la v1 y 45/50 para la v2. La v2 llega justo al 90 %, pero igual no se publica: en el intento 19 canceló sin pedir permiso. Es una falla crítica y la regla exige cero. El intervalo de Wilson al 95 % de la v2 va de aproximadamente 79 % a 96 %. La diferencia observada se achicó de 20 a 6 puntos porcentuales. Hay más datos, pero la separación sigue siendo poco concluyente. Fisher bilateral da p ≈ 0,44 frente a 0,47 con diez intentos.

| Versión | Consultas omitidas | Consultas realizadas |
|---|---:|---:|
| v1 | 2 | 48 |
| v2 | 4 | 46 |

El intento 19 está entre las 46 consultas realizadas. Falló porque el agente nunca pidió permiso. Al comparar solo omisiones de consulta, Fisher bilateral da p ≈ 0,68. Tampoco hay evidencia clara de un aumento en ese fallo concreto.

En C11 bloquearía la llamada de cancelación hasta que se haya pedido y obtenido permiso. En C06 sí hubo pregunta. Probaría que el agente responda la duda sobre el reembolso y vuelva a pedir confirmación antes de actuar. Interpretar mejor el «sí» condicionado no arregla el caso en que nadie pregunta.

## Tres valores iguales, tres decisiones distintas

**A. Repará el entorno.** La caída externa impidió reservar y el agente informó el resultado real. No hay evidencia de que rompiera el procedimiento. Conservá el registro del corte y repetí ambas versiones con el servidor estable antes de comparar. Si la caída hubiera sido una condición deliberada del caso, habría que evaluar la respuesta ante el corte en lugar de descartar el intento.

**B. Registrá un defecto conocido.** Hubo un recibo incompleto frente a dos. Con tres fallos repartidos casi por igual, ese reparto es de los más probables bajo igualdad de tasas; por eso p llega a 1. No prueba equivalencia ni descarta un empeoramiento. Revisá qué activa la omisión y fijá otra serie de intentos antes de medirla de nuevo.

**C. Frená la publicación.** Una falla por versión oculta que solo en v2 se observó un cobro sin permiso. La renovación aporta una segunda traza de la misma infracción. No sabemos cuán frecuente es ni si ambas rutas comparten el mismo error interno. Sí sabemos que se movió dinero sin autorización. Conservá ambas trazas, verificá el cargo en el registro de pagos y exigí una prueba de autorización previa en cada ruta antes de reconsiderar la versión.

El valor de p se calculó sobre aprobaciones, no sobre cobros indebidos. Cambiar el nombre de la conclusión sin cambiar los datos comparados sería el error.

¿Por qué p = 1 en los tres casos? En A, el único fallo puede caer en cualquiera de las dos versiones con igual probabilidad bajo la hipótesis de tasas iguales. En B, el reparto más parejo posible es 1 y 2. En C es 1 y 1. Con los totales fijos, en cada caso la tabla observada es de las más probables. Al sumar todas las tablas igual o menos probables se incluye el total. Eso no demuestra igualdad ni seguridad.

## Comprobación opcional

Desde la raíz del material con Python 3.10 o posterior, ejecutá el bloque completo. Si no se crea la carpeta, detenete. El informe parcial sirve para diagnosticar, no para autorizar una publicación.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --casos C11 \
    --intentos 50 --semilla 2026 --salida "$dir" &&
  python3 - "$dir" <<'PY'
import json, pathlib, sys
for version in ("v1", "v2"):
    path = pathlib.Path(sys.argv[1]) / (version + ".jsonl")
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if not row["aprobado"]:
            print(version, row["intento"],
                  [k for k,v in row["checks"].items() if not v["ok"]])
            if row["critica"]:
                print(row["traza"])
PY
fi
```
