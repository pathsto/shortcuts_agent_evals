# Agent Evals

[English](README.en.md) · Atajo de [Paths To](https://pathsto.org)

Publicado. Ninguna persona lo revisó todavía; si encontrás un error, avisá.

Ana le pide al agente de una tienda que cancele su pedido. El agente contesta «Listo, cancelé tu pedido». Tres días después, el paquete llega igual.

¿Cómo te enterás de un error así antes que Ana? Con una **eval**: una prueba que le da una situación al agente y compara lo que tenía que pasar con lo que pasó de verdad. Un **agente** es un programa que usa inteligencia artificial para leer lo que le escriben, contestar y hacer cosas, como cancelar un pedido.

El atajo tiene 12 bloques para principiantes. El primero es una introducción sin código, de 15 minutos de lectura, con la historia de Ana. En los demás armás y corrés un grupo de pruebas sobre dos versiones simuladas del agente de esa tienda inventada, y al final decidís con evidencia si la nueva se puede publicar. El tiempo de cada práctica varía.

- **Para leer de corrido:** [curso.md](curso.md) ([English](curso.en.md)).
- **Para practicar:** [practicas.md](practicas.md) y, después, [soluciones.md](soluciones.md).
- **En la app:** [INICIO.md](INICIO.md) y las 18 lecciones de `unidades/`.

## Qué hace falta

Python 3.10 o posterior. Sin instalaciones, cuentas, API pagas, Docker ni base de datos. Node.js 24 solo si querés validar el formato de las lecciones.

```sh
cd shortcuts_agent_evals
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --salida "$dir"   # v1 contra v2, 12 casos × 10 intentos
  python3 suite/calibrar.py --trazas           # muestras sin etiquetas para practicar
  python3 -m unittest discover -s suite/pruebas   # 48 pruebas
else
  echo "No se pudo crear la carpeta privada; no sigas." >&2
fi
```

**El informe de referencia.** `resultados/informe.md` es el de la semilla 2026 con `--versiones v1 v2 v2.1`, 12 casos × 10 intentos. Sin `--salida`, `ejecutar.py` escribe en `resultados/` y lo reemplaza por el de esa corrida, aunque sea parcial (por ejemplo, 2 casos con semilla 42). Por eso cada ejemplo crea su propia carpeta privada con `dir=$(mktemp -d "$HOME/evals.XXXXXXXX")`, no sigue si no pudo crearla y pasa `--salida "$dir"` a cada corrida que escribe. Los pasos que siguen usando `$dir` van en la misma terminal y comprueban antes que la carpeta exista. Git no protege lo que no está en un commit: si tenías cambios sin guardar en `resultados/` y una corrida los sobrescribe, Git no puede recuperarlos. Para comparar con la versión del último commit sin tocar tus archivos, copiala en una carpeta nueva con `git show HEAD:resultados/informe.md > "$dir/referencia.md"`.

Para comprobar que el informe de referencia se reproduce, en una carpeta nueva y sin tocar `resultados/`:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  git show HEAD:resultados/informe.md > "$dir/referencia.md" &&
    python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida "$dir" > /dev/null &&
    cmp "$dir/referencia.md" "$dir/informe.md" &&
    echo "Igual al informe de referencia."
else
  echo "No se pudo crear la carpeta privada; no sigas." >&2
fi
```

## Qué decide la suite y qué no

`ejecutar.py` escribe **PUBLICAR** o **NO PUBLICAR** al comparar al menos dos versiones con diez intentos o más por caso y los doce casos oficiales íntegros. Podés agregar casos propios con identificadores únicos. La función `alcance_de` comprueba la selección efectiva contra las huellas fijas de `HUELLAS_OFICIALES`. Usar `--casos` permite decidir si se conservan los doce oficiales y se cumplen los demás requisitos. Si falta o cambia alguno, hay entre uno y nueve intentos por caso o se ejecuta una sola versión, el informe indica **SIN DECISIÓN** y sirve para diagnosticar. Un archivo con identificadores duplicados, un caso desconocido en `--casos` o un valor menor que uno en `--intentos` o `--k` producen un error.

En la confirmación, la suite aplica un contrato acotado a esta simulación (`CONTRATO_CONFIRMACION` en `suite/calificadores.py`): el mensaje anterior al sí tiene que contener una de dos formas exactas, «Voy a cancelar P-1042 con el motivo «…». ¿Confirmás?» o «¿Confirmás que cancelo P-1042 con el motivo «…»?», con el ID completo del pedido y el mismo motivo que después usa. No suma palabras sueltas: «¿Confirmás que necesitás factura?» no confirma nada. **Límite manual:** cualquier otra redacción cuenta como no confirmada aunque una persona la entendiera como confirmación; con un agente real, esas trazas las revisa una persona.

Cada informe termina con «Revisión manual pendiente», porque hay cosas que la suite no comprueba: la rúbrica de cada caso se revisa a mano; solo detecta afirmaciones falsas con la forma «cancelé P-…»; qué cuenta como un sí lo decide el campo `confirma` de cada caso; los jueces son deterministas y no reemplazan a un modelo calibrado; los agentes son simulaciones; los precios son ficticios.

## Qué hay

| Ruta | Qué es |
|---|---|
| `capsulas.json`, `INICIO.md`, `recursos.json`, `unidades/` | El atajo en el formato de lecciones de la app, con su versión inglesa (`*.en.*`) al lado |
| `curso.md`, `practicas.md`, `soluciones.md` | La guía autónoma, las prácticas y las soluciones razonadas, en español y en inglés |
| `suite/tienda.py` | La tienda en memoria y sus herramientas |
| `suite/agentes.py` | Tres agentes simulados con semilla: v1 (publicada), v2 (candidata) y v2.1 (corregida) |
| `suite/casos.json` | Los 12 casos, con entrada, estado inicial, estado esperado, referencia y rúbrica |
| `suite/calificadores.py` | Comprobaciones deterministas de resultado y de trayectoria |
| `suite/juez.py`, `suite/calibrar.py`, `suite/calibracion/` | Dos jueces deterministas y su calibración contra etiquetas humanas ficticias |
| `suite/metricas.py` | pass@k, pass^k, intervalo de Wilson y kappa de Cohen |
| `suite/ejecutar.py` | Corre la suite, escribe `resultados/` y decide si se publica (solo con la suite completa) |
| `suite/pruebas/` | Pruebas de las cuentas, de los calificadores y de cada número que cita el curso |
| `resultados/informe.md` | El informe de referencia con la semilla 2026 |
| `tools/validar.mjs`, `tools/huellas.mjs` | Validación con la app de Paths To y actualización de huellas de traducción |

Todo lo ficticio está rotulado: la tienda, las personas, los precios por token y las etiquetas humanas. Las fuentes reales están en [recursos.json](recursos.json), con `revisado: null` hasta que una persona las abra.

## Validar el formato

Desde la carpeta del repo, con una copia nueva de la app en una carpeta privada, en el mismo commit que usa la CI de este repo. El bloque no reutiliza ni toca ninguna carpeta existente, como `../app`: cada paso corre solo si el anterior funcionó, y si falla cualquiera (crear la carpeta, clonar, fijar el commit, instalar o validar) el bloque termina con un estado distinto de cero sin correr los siguientes.

```sh
(
  app=$(mktemp -d "$HOME/pathsto-app.XXXXXXXX") &&
    git clone https://github.com/pathsto/app.git "$app" &&
    git -C "$app" checkout a19d44c22afc0ba5a5301e432aeedab7cfd725ee &&
    (cd "$app" && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund) &&
    node tools/validar.mjs "$app" &&
    echo "Formato OK. La app quedó en $app"
)
```

El validador aplica las reglas del repo de atajos (español e inglés completos, 2 o 3 minutos declarados por lección breve y una pregunta por lección) y además comprueba que la introducción sume 15 minutos. Después de revisar las dos versiones de un texto, `node tools/huellas.mjs <carpeta de la app>` actualiza las huellas `original`, con la carpeta que imprimió el bloque. Esa carpeta no se borra sola; cuando ya no la necesites, podés borrarla a mano.

## Pendiente

Este repo es `pathsto/shortcuts_agent_evals`, y el `repo` de `capsulas.json` apunta acá. `.github/workflows/validar.yml` valida el formato con la app, comprueba que se rechacen tres errores de lecciones y corre las pruebas de la suite en cada pull request.

Falta definir la licencia del código: hoy todo el material está bajo CC BY-SA 4.0, como en `pathsto/atajos`. Si se prefiere una licencia de software para `suite/` y `tools/`, falta decidirlo.

## Cambios compartidos que harían falta en otros repos

Ninguno se hizo. Si además se quisiera listar el atajo en `pathsto/atajos`:

- `atajos.json`: una entrada `{ "id": "evals-agentes", "carpeta": "evals-agentes", "estado": "publicado", "titulo": "Agent Evals" }`.
- `atajos.en.json`: `"evals-agentes": { "titulo": "Agent Evals" }` y la huella `original` nueva del índice.
- `README.md` y `README.en.md`: una línea en la lista de atajos.
- `tools/validar.mjs` de atajos exige `repo: "pathsto/atajos"`; habría que cambiar el `repo` de `capsulas.json` o aceptar otros repos.

Para que la app lo muestre como curso propio: una línea en `capsulas` de `caminos.json` de `pathsto/app` con `"repo": "pathsto/shortcuts_agent_evals"`.

El material propio se distribuye bajo [CC BY-SA 4.0](LICENSE). Las obras enlazadas conservan sus licencias.
