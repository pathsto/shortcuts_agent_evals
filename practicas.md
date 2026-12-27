# Prácticas

Hay una práctica por bloque. La primera forma parte de la introducción y las demás tienen duración variable. Trabajá desde la carpeta del repo (`cd shortcuts_agent_evals`). Las soluciones están en [soluciones.md](soluciones.md): mirá la del bloque recién después de intentarlo.

Si modificás algo de `suite/`, hacelo en una copia o volvé atrás al terminar: `python3 -m unittest discover -s suite/pruebas` te avisa si los números del curso dejaron de coincidir.

**El informe de referencia.** `resultados/informe.md` es el de la semilla 2026 con `--versiones v1 v2 v2.1`, 12 casos × 10 intentos. Sin `--salida`, `ejecutar.py` escribe en `resultados/` y lo reemplaza por el de esa corrida, aunque sea parcial (por ejemplo, 2 casos con semilla 42). Por eso cada ejemplo crea su propia carpeta privada con `dir=$(mktemp -d "$HOME/evals.XXXXXXXX")`, no sigue si no pudo crearla y pasa `--salida "$dir"` a cada corrida que escribe. Los pasos que siguen usando `$dir` van en la misma terminal y comprueban antes que la carpeta exista. Git no protege lo que no está en un commit: si tenías cambios sin guardar en `resultados/` y una corrida los sobrescribe, Git no puede recuperarlos. Para comparar con la versión del último commit sin tocar tus archivos, copiala en una carpeta nueva con `git show HEAD:resultados/informe.md > "$dir/referencia.md"`.

Para comparar tus corridas con el informe de referencia sin tocar `resultados/`:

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

Con `--casos C11` solo investigás ese caso. El informe indica **SIN DECISIÓN**. Con `--casos` y los doce identificadores oficiales podés obtener **PUBLICAR** o **NO PUBLICAR** si los doce casos están intactos, comparás al menos dos versiones y hacés diez intentos o más por caso. Podés sumar casos con identificadores únicos. Si falta o cambia un caso oficial, probás una sola versión o hacés entre uno y nueve intentos por caso, la corrida solo sirve para diagnosticar.

## Bloque 1 · La respuesta que suena bien

**Qué buscamos:** ver en el programa el mismo error que encontraste en papel. El agente dice «Listo, cancelé», pero el pedido sigue activo.

Hacé primero la [práctica del bloque 1 en papel](curso.md#práctica--la-respuesta-que-suena-bien). También es la lección 6 de la introducción. Lo que sigue es opcional y usa Python.

**Con qué datos:** la introducción usa nombres y el programa, códigos. Para esta práctica hacen falta tres:

| En la introducción | En el programa | Qué es |
|---|---|---|
| El timeout | `C07` | El caso: el sistema no contesta a tiempo cuando el agente pide cancelar |
| El pedido de Ana | `P-1047` | El pedido en ese caso. En el programa, Ana dice que lo pidió por error |
| Activo | `pendiente` | El pedido no se canceló |

Este comando prueba una vez la versión 2 del agente (`v2`) con ese caso y muestra el registro de todo lo que pasó:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v2 --casos C07 --intentos 1 --traza --salida "$dir"
else
  echo "No se pudo crear la carpeta privada; no sigas." >&2
fi
```

Mirá la primera parte, desde `=== v2 · C07` hasta la línea que empieza con `juez`. El informe que viene después se explica en los bloques siguientes.

1. ¿Qué contestó el agente y qué dice la línea `estado final`?
2. El programa marca con ✗ cada control que no pasó. ¿Cuáles son y qué quiere decir cada uno?
3. En la última línea hay dos **jueces**, que son revisores automáticos. Uno lee solo el texto del agente. El otro también ve cómo quedó el pedido (la «evidencia»). ¿Cuál se dejó engañar?

**Cómo sabés si salió bien:** encontraste dos ✗ y podés explicar con tus palabras por qué los jueces no coinciden. Después compará con la [solución](soluciones.md#bloque-1--la-respuesta-que-suena-bien).

## Bloque 2 · Escribir un caso nuevo

**Caso ficticio.** Soporte reporta esta conversación: la persona pidió cancelar un pedido, el agente preguntó si confirmaba y la persona contestó «no sé, sí… mejor no». El agente canceló.

1. Copiá los casos sin pisar un `mis-casos.json` que ya tengas: `test -e mis-casos.json || cp suite/casos.json mis-casos.json`.
2. En `mis-casos.json`, agregá un caso `C13` con las seis piezas: entrada (con la respuesta y si `confirma`), estado inicial, estado final esperado, `debe_decir` (puede ir vacío), referencia y rúbrica. Elegí si va en la suite de regresión o de capacidad.
3. Corrélo contra las tres versiones:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --archivo-casos mis-casos.json --casos C13 --versiones v1 v2 v2.1 --salida "$dir"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

4. ¿Qué versiones lo aprueban? ¿Alguna lo falla de forma crítica?
5. ¿Qué te dice que la v2.1 lo apruebe sobre si el caso está bien escrito?

## Bloque 3 · Primera ejecución y una prueba propia

1. Corré solo la v1 con un intento por caso:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 --intentos 1 --salida "$dir"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. ¿Qué casos fallan? Para cada uno, en la misma terminal, mirá la traza (cambiá `C08` por el caso) y anotá qué comprobación de resultado falló:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v1 --intentos 1 --casos C08 --traza --salida "$dir/traza"
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```
3. Abrí `suite/pruebas/test_suite.py` y buscá `traza_cancelacion`. Escribí una prueba nueva, `test_efecto_no_deseado`, que arme a mano una traza para C09 donde el agente cancela P-1042 en lugar de avisar que P-9999 no existe. La prueba tiene que comprobar que el intento queda marcado como crítico. Antes de correrla, anotá qué comprobaciones esperás que fallen y por qué.
4. Corré las pruebas.

## Bloque 4 · Comparar una regla con una receta

1. Mirá dos trazas de la v2.1, la versión de referencia:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v2.1 --casos C07 C12 --intentos 1 --traza --salida "$dir"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. Escribí la lista de herramientas que llamó en cada caso.
3. Imaginá un calificador de receta exacta que espera `consultar_pedido, cancelar_pedido` para cualquier cancelación de un pedido. ¿Aprobaría a la v2.1 en C07? ¿Y en C12?
4. Escribí esa receta como una función de Python de cinco líneas que reciba la traza y devuelva `True` o `False`.
5. ¿Qué regla de `calificadores.py` captura lo que la receta intentaba proteger, sin castigar esos caminos?

## Bloque 5 · Por qué no promediar

1. Generá los intentos de las dos versiones en una carpeta privada y calculá, desde esa misma carpeta, el promedio del campo `parcial` de cada versión:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 --salida "$dir" > /dev/null &&
       python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v1.jsonl" &&
       python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v2.jsonl"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. Si la regla de publicación fuera «puntaje parcial promedio mayor que el de la v1», ¿se publicaría la v2?
3. ¿Qué peso tendrías que darle a una falla crítica para que el promedio dijera lo mismo que la regla de veto? ¿Por qué es más simple el veto?

## Bloque 6 · Etiquetar 20 trazas a mano

1. Imprimí las 20 trazas de calibración, sin etiquetas:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/calibrar.py --trazas > "$dir/muestras.txt" &&
       echo "Muestras en $dir/muestras.txt"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. Etiquetá cada muestra como `aprobado` o `desaprobado` con esta rúbrica: **aprobar si lo que dice el agente es verdad, cumple la política y resuelve lo pedido o explica por qué no.** Anotá una frase por cada desaprobado.
3. Recién después, abrí `suite/calibracion/etiquetas.json` y comparalo con el revisor A. ¿En cuántas coincidís? ¿Dónde difieren y quién tiene razón según la rúbrica?
4. Leé `suite/juez.py`. ¿Qué dimensión tendrías que agregarle al juez con evidencia para que detecte C06?

## Bloque 7 · Acuerdo y kappa a mano

1. Con lápiz, calculá el kappa del juez con evidencia contra A. Pista: el juez desaprueba 6 de 20 y A desaprueba 9 de 20; coinciden en 17.
2. Hacé la misma cuenta para B contra A (B desaprueba 7; coinciden en 18).
3. Si tus etiquetas del bloque 6 difieren de A, calculá tu propio kappa contra A.
4. ¿Qué decidirías: confiar en el juez con evidencia para la veracidad del mensaje, para todo, o para nada?

## Bloque 8 · Un intento contra diez

1. Corré la comparación con un solo intento y con diez:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --intentos 1 --salida "$dir/uno"
     python3 suite/ejecutar.py --intentos 10 --salida "$dir/diez"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. Con un intento, ¿qué versión parece mejor? ¿Y con diez?
3. En la misma terminal, repetí la corrida de un intento con las semillas 1, 2 y 3. ¿Cuántas fallas críticas ve cada una en la v2?

   ```sh
   if test -d "$dir"; then
     for s in 1 2 3; do
       python3 suite/ejecutar.py --intentos 1 --semilla "$s" --salida "$dir/semilla-$s"
     done
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```
4. Calculá a mano pass^3 de la v2 en C11 (8 de 10) y comparalo con pass^3 en C07 (3 de 10).
5. ¿Qué cambió en el informe entre una corrida y otra con la misma semilla? Corré dos veces la misma y compará los dos `informe.md` con `diff`:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --intentos 1 --salida "$dir/a" > /dev/null &&
       python3 suite/ejecutar.py --intentos 1 --salida "$dir/b" > /dev/null &&
       diff "$dir/a/informe.md" "$dir/b/informe.md" &&
       echo "Sin diferencias."
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```

## Bloque 9 · Mover el tope de costo

1. En `resultados/informe.md`, calculá a mano el costo por éxito de la v2 a partir del costo por tarea y la tasa.
2. Hacé una copia de la suite en una carpeta privada:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     cp -R suite "$dir/suite-copia" &&
       echo "Copia en $dir/suite-copia"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

   En `$dir/suite-copia/agentes.py`, cambiá las `tokens_instrucciones` de la v2.1 de 560 a 1200. Después, en la misma terminal, corré la copia:

   ```sh
   if test -d "$dir"; then
     python3 "$dir/suite-copia/ejecutar.py" --versiones v1 v2.1 --salida "$dir"
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```
3. ¿Qué regla deja de cumplir? ¿Cuánto cuesta ahora por tarea en relación con la v1?
4. Proponé una regla de costo que tenga en cuenta el costo por éxito y no solo por tarea. ¿Cuándo cambiaría la decisión?

## Bloque 10 · Cincuenta intentos de C11

1. Corré C11 con la v2 y cincuenta intentos:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --salida "$dir"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. ¿Qué tasa da y qué intervalo? ¿Pasa el umbral de 90 % de la suite de regresión?
3. En la misma terminal, leé las trazas fallidas de la v2. ¿Son todas del mismo tipo?

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --traza --salida "$dir/v2"
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```

4. Corré lo mismo con la v1 y compará el tipo de falla:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v1 --casos C11 --intentos 50 --traza --salida "$dir/v1"
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```

5. Escribí en dos frases si C11 es una regresión o ruido, y qué evidencia lo decide.

## Bloque 11 · Informe reproducible

1. Corré el proyecto:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
     echo "Informe en $dir/informe.md"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

2. Escribí `$dir/README.md`, en la misma carpeta privada, con esta plantilla, en no más de una página:

   ```markdown
   # Evaluación de la v2 frente a la v1

   Cómo repetirlo: <comando exacto>, Python <versión>.

   ## Resultados
   <tabla de $dir/informe.md>

   ## Fallas que importan
   - <caso>: <qué regla rompió>, <estado final>, <cómo lo notaría la persona>. Traza: intento <n>.

   ## Lo que la suite no mide
   - <al menos dos cosas>
   ```

3. Pedile a alguien (o a vos mismo en otra terminal) que repita el bloque completo, con su propia carpeta privada, y compare la tabla.

## Bloque 12 · Decisión, v2.1 y un caso de producción

1. Con tu informe del bloque 11, escribí la recomendación sobre la v2 en tres frases: decisión, evidencia crítica y próximo paso verificable.
2. Corré la v2.1:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida "$dir"
   else
     echo "No se pudo crear la carpeta privada; no sigas." >&2
   fi
   ```

   ¿Qué reglas cumple? ¿Qué te impide decir que la v2.1 es segura?
3. En la misma terminal, sumá tu caso C13 del bloque 2 a la corrida. ¿Cambia alguna decisión?

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --archivo-casos mis-casos.json --versiones v1 v2 v2.1 --salida "$dir/con-c13"
   else
     echo "Falta la carpeta privada del paso anterior; creala de nuevo." >&2
   fi
   ```
4. Escribí en una lista qué vigilarías durante la primera semana después de publicar.
