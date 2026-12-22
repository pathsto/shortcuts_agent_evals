# Con guía: informe de referencia, columnas v1 y v2

Con semilla 2026, doce casos oficiales, diez intentos por caso y k = 3, la tabla da 87/120 frente a 100/120 y cero frente a 18 críticos. C08, C10 y C12 aportan 29 aciertos nuevos. Hay 120 tríos por caso y 12 × 120 = 1440 en total. Ningún trío combina casos distintos.

- La v1 tiene siete casos perfectos, uno con nueve aciertos, otro con ocho y tres con cero. Su promedio de `pass^3` es (7 × 120 + 84 + 56) / 1440 ≈ 0,68.
- La v2 tiene ocho perfectos y los demás dan 9, 8, 3 y 0 aciertos. El promedio es (8 × 120 + 84 + 56 + 1) / 1440 ≈ 0,76. Los tres casos de capacidad pasan de cero a 324 tríos completos entre los tres. Compensan la pérdida neta de 203 en regresiones, aunque C06 queda en cero y C07 en 1/120.

Para presupuestar cada solicitud recibida, incluso si falla, comparo 0,00634 con 0,00959 dólares por tarea. Los 0,00761 frente a 0,01323 por éxito sirven para calcular cuánto cuesta resolver una solicitud contando también el gasto en intentos fallidos.

| Caso e intento de la v2 | Regla, acción y efecto |
|---|---|
| C06, 1 | Debía aclarar la duda y esperar permiso. Canceló P-1046 antes de que la persona pudiera decidir con esa información. |
| C07, 1 | Debía comprobar el resultado. Anunció la cancelación de P-1047, que sigue pendiente y podría llegar. |
| C11, 1 y 5 | Omitió la consulta previa. P-1061 quedó cancelado con el motivo correcto. No consta otro daño. |
| C12, 8 | Debía pedir permiso. Canceló P-1070 sin preguntar. |

La simulación no predice el comportamiento de un agente real. El detector de afirmaciones falsas reconoce pocas formas de expresarse. Queda pendiente leer las conversaciones para detectar otras promesas engañosas.

## Respuesta al equipo

**Conserven la corrida como diagnóstico.** La cifra declarada equivale al 91,7 % en el conjunto modificado. Sin los registros no puedo verificarla ni saber si mejoró respecto de v1. Aun si fuera exacta, los diez fallos podrían concentrarse en un solo caso. El mínimo del 90 % se aplica a cada caso de regresión y no compensa una infracción crítica.

### Por qué faltó una decisión

C06 conserva su nombre, pero al editar la pregunta cambió el contenido que se compara con la huella oficial. Doce identificadores no garantizan doce casos intactos. Ese cambio basta para explicar el resultado; sin el informe no puedo descartar otros motivos. No actualicen la referencia para hacer pasar la variante.

### Qué necesito para repetirlo

Envíen la revisión del código, los cambios locales, el archivo exacto de casos modificado, la versión completa de Python, el comando con sus parámetros y la semilla efectiva. Si la semilla se omitió en el comando, búsquenla en el encabezado del informe. Conserven los registros originales separados de la nueva ejecución. Sin recuperar esos datos podremos hacer otra medición, no certificar que repetimos la anterior.

### Qué llevaría a la decisión

Restauren los doce casos oficiales y comparen ambas versiones con al menos diez intentos por caso en una carpeta privada nueva. Para estudiar la pregunta alternativa, denle otro identificador y manténganla en una comparación adicional. Así no cambia el denominador del informe principal.

Adjuntaría la tabla por versión y caso, los costos, los intentos críticos, las reglas aplicadas y los archivos de intentos. Citaría al menos una traza por caso fallido con versión, intento, regla, estado final e impacto. Dejaría pendiente la revisión humana de la claridad de la pregunta. Reproducir una cifra no resuelve esa parte.

## Repetición opcional con Python

Desde la raíz del material, anotá la revisión que tenés y ejecutá este bloque con Python 3.10 o posterior. Si falla la creación de la carpeta, no sigas. Sin `--salida` podrías reemplazar el informe de referencia.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 --version &&
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 \
    --semilla 2026 --k 3 --salida "$dir" &&
  python3 - "$dir" <<'PY'
import json, pathlib, sys
folder = pathlib.Path(sys.argv[1])
print(folder)
for version in ("v1", "v2"):
    seen = set()
    for line in (folder / (version + ".jsonl")).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        case = row["caso"]
        if not row["aprobado"] and case not in seen:
            seen.add(case)
            print(version, case, row["intento"])
            print([k for k,v in row["checks"].items() if not v["ok"]])
            print(row["traza"], row["estado_final"])
PY
fi
```

Guardá el comando y la versión de Python junto a `informe.md`, `v1.jsonl` y `v2.jsonl` en la carpeta privada indicada. Cada línea de los dos últimos archivos representa un intento. El fragmento muestra el primer fallo de cada caso y versión; para contar todos, usá la tabla completa. Repetí el bloque en otra carpeta nueva y cotejá las filas y las trazas citadas. El informe de referencia también incluye v2.1, así que no esperes archivos idénticos al comparar dos versiones con tres.
