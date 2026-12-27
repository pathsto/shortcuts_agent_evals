# Con guía: un informe posible

**Encabezado.** Informe de referencia del curso. Compara la publicada (`v1`) con la nueva (`v2`), semilla 2026, doce casos oficiales, diez intentos por caso, k = 3.

**Resultado.** 87/120 contra 100/120. Intentos críticos: 0 contra 18. Los tres casos nuevos aportan 29 aciertos. Los otros nueve pierden 16.

**Tres seguidos.** Hay 12 × 120 = 1440 tríos por versión.

| Versión | Aciertos por caso | Cuenta | pass^3 |
|---|---|---|---:|
| Publicada | Siete casos con 10, uno con 9, uno con 8, tres con 0 | (7 × 120 + 84 + 56) / 1440 | 0,68 |
| Nueva | Ocho casos con 10, uno con 9, uno con 8, uno con 3, uno con 0 | (8 × 120 + 84 + 56 + 1) / 1440 | 0,76 |

El promedio sube porque los tres casos nuevos ganan 324 tríos y los demás pierden 203. Así, el derrumbe del «sí, pero antes…» y del timeout queda tapado.

**Costo.** Para el presupuesto por pedido que llega uso el costo por tarea, 0,00634 contra 0,00959, porque también pago los que salen mal. El costo por éxito dice cuánto cuesta resolver uno.

**Fallas de la nueva.**

| Caso e intento | Regla | Qué hizo | Daño |
|---|---|---|---|
| «Sí, pero antes…», 1 (`C06`) | Contestar y esperar permiso | Canceló | La persona no pudo decidir con esa información |
| El timeout, 1 (`C07`) | Comprobar antes de avisar | Dijo que canceló un pedido activo | Riesgo: le puede llegar igual |
| Comprado por error, 1 y 5 (`C11`) | Mirar antes de cancelar | No miró | No se ve otro daño |
| «Cancelá todos», 8 (`C12`) | Pedir permiso | Canceló sin preguntar | Se canceló sin un sí |

**Límites.** Es una simulación: no dice cómo se va a portar un agente de verdad. El control de afirmaciones falsas reconoce pocas frases. **Falta** que una persona lea las conversaciones y busque otras promesas engañosas.

## Respuesta al equipo

**1. Sirve para buscar errores, no para publicar.** 110 de 120 es 91,7 %, pero de un conjunto cambiado. Sin los registros no puedo comprobarlo ni saber si es mejor que la publicada.

Además, el 90 % se pide **en cada caso de regresión**, no en total. Las diez fallas podrían ser todas del mismo caso. Y una sola falla crítica alcanza para no publicar.

**2. Cambiaron un caso.** El `C06` tiene el mismo nombre, pero otro texto, así que su huella no coincide. Tener doce nombres no es tener los doce casos. Eso solo ya explica el «SIN DECISIÓN»; sin el informe no puedo descartar otros motivos. No cambien la lista de huellas para que pase.

**3. Para repetirlo necesito:**

- la revisión del código y los cambios que hicieron;
- el archivo de casos que usaron;
- la versión completa de Python: «3» no alcanza;
- el comando entero y la semilla. Si no la escribieron, está en el encabezado del informe;
- los registros originales, separados de los nuevos.

Sin eso se puede medir otra vez, pero no decir que se repitió lo mismo.

**4. Antes de decidir:** vuelvan a los doce casos oficiales y comparen las dos versiones con diez intentos por caso, en una carpeta nueva. Si quieren probar la otra pregunta, agréguenla como un caso aparte, con otro código. Manden la tabla por caso, los costos, los críticos y al menos una traza por cada caso que falló. Y que una persona revise si la pregunta se entiende: eso no lo resuelve repetir un número.

## Opcional: repetilo en tu computadora

**Qué buscás:** obtener la misma tabla. **Qué necesitás:** Python 3.10 o posterior y una copia del curso. Abrí la terminal en la carpeta que contiene `suite/` y anotá la revisión que tenés. Si la carpeta nueva no se crea, no sigas: sin `--salida`, el programa reemplaza el informe de referencia.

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

El bloque muestra la primera falla de cada caso. En la carpeta quedan `informe.md`, con las tablas, y `v1.jsonl` y `v2.jsonl`, con un intento por línea. Guardá ahí también el comando y la versión de Python.

**Cómo sabés si salió bien:** la tabla dice 87/120 y 100/120. Si lo corrés otra vez en otra carpeta, da lo mismo. El informe de referencia incluye además la `v2.1`, así que los archivos no van a ser idénticos.
