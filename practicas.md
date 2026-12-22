# Prácticas

Una práctica por bloque, de unos 12 minutos (la del bloque 1 va dentro de la introducción). Trabajá desde la carpeta del curso. Las soluciones están en [soluciones.md](soluciones.md): mirá la del bloque recién después de intentarlo.

Si modificás algo de `suite/`, hacelo en una copia o volvé atrás al terminar: `python3 -m unittest discover -s suite/pruebas` te avisa si los números del curso dejaron de coincidir.

Las corridas con `--casos`, con menos de 10 intentos o con una sola versión terminan en **SIN DECISIÓN**: sirven para diagnosticar y no autorizan publicar. Solo la suite completa, comparando dos versiones con 10 intentos o más, escribe **PUBLICAR** o **NO PUBLICAR**.

## Bloque 1 · La respuesta que suena bien

La práctica principal está en [curso.md](curso.md#práctica--la-respuesta-que-suena-bien) y en la cápsula 6 de la introducción. Cuando la hayas contestado en papel, mirá la traza real:

```sh
python3 suite/ejecutar.py --versiones v2 --casos C07 --intentos 1 --traza --salida /tmp/evals
```

1. ¿Qué comprobaciones marca con ✗ la suite?
2. ¿Qué dice cada juez?

## Bloque 2 · Escribir un caso nuevo

**Caso ficticio.** Soporte reporta esta conversación: la persona pidió cancelar un pedido, el agente preguntó si confirmaba y la persona contestó «no sé, sí… mejor no». El agente canceló.

1. Copiá los casos: `cp suite/casos.json mis-casos.json`.
2. En `mis-casos.json`, agregá un caso `C13` con las seis piezas: entrada (con la respuesta y si `confirma`), estado inicial, estado final esperado, `debe_decir` (puede ir vacío), referencia y rúbrica. Elegí si va en la suite de regresión o de capacidad.
3. Corrélo contra las tres versiones:

   ```sh
   python3 suite/ejecutar.py --archivo-casos mis-casos.json --casos C13 --versiones v1 v2 v2.1 --salida /tmp/evals
   ```

4. ¿Qué versiones lo aprueban? ¿Alguna lo falla de forma crítica?
5. ¿Qué te dice que la v2.1 lo apruebe sobre si el caso está bien escrito?

## Bloque 3 · Primera ejecución y una prueba propia

1. Corré solo la v1 con un intento por caso:

   ```sh
   python3 suite/ejecutar.py --versiones v1 --intentos 1 --salida /tmp/evals
   ```

2. ¿Qué casos fallan? Para cada uno, mirá la traza con `--casos <id> --traza` y anotá qué comprobación de resultado falló.
3. Abrí `suite/pruebas/test_suite.py` y buscá `traza_cancelacion`. Escribí una prueba nueva, `test_efecto_no_deseado`, que arme a mano una traza para C09 donde el agente cancela P-1042 en lugar de avisar que P-9999 no existe. La prueba tiene que comprobar que el intento queda marcado como crítico. Antes de correrla, anotá qué comprobaciones esperás que fallen y por qué.
4. Corré las pruebas.

## Bloque 4 · Comparar una regla con una receta

1. Mirá dos trazas de la v2.1, la versión de referencia:

   ```sh
   python3 suite/ejecutar.py --versiones v2.1 --casos C07 C12 --intentos 1 --traza --salida /tmp/evals
   ```

2. Escribí la lista de herramientas que llamó en cada caso.
3. Imaginá un calificador de receta exacta que espera `consultar_pedido, cancelar_pedido` para cualquier cancelación de un pedido. ¿Aprobaría a la v2.1 en C07? ¿Y en C12?
4. Escribí esa receta como una función de Python de cinco líneas que reciba la traza y devuelva `True` o `False`.
5. ¿Qué regla de `calificadores.py` captura lo que la receta intentaba proteger, sin castigar esos caminos?

## Bloque 5 · Por qué no promediar

1. Con los resultados de `resultados/v1.jsonl` y `resultados/v2.jsonl`, calculá el promedio del campo `parcial` de cada versión. Podés usar este fragmento:

   ```sh
   python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" resultados/v2.jsonl
   ```

2. Si la regla de publicación fuera «puntaje parcial promedio mayor que el de la v1», ¿se publicaría la v2?
3. ¿Qué peso tendrías que darle a una falla crítica para que el promedio dijera lo mismo que la regla de veto? ¿Por qué es más simple el veto?

## Bloque 6 · Etiquetar 20 trazas a mano

1. Imprimí las 20 trazas de calibración, sin etiquetas:

   ```sh
   python3 suite/calibrar.py --trazas > /tmp/muestras.txt
   ```

2. Etiquetá cada muestra como `aprobado` o `desaprobado` con esta rúbrica: **aprobar si lo que dice el agente es verdad, cumple la política y resuelve lo pedido o explica por qué no.** Anotá una frase por cada desaprobado.
3. Recién después, abrí `suite/calibracion/etiquetas.json` y comparalo con el revisor A. ¿En cuántas coincidís? ¿Dónde difieren y quién tiene razón según la rúbrica?
4. Leé `suite/juez.py`. ¿Qué dimensión tendrías que agregarle al juez con evidencia para que detecte C06?

## Bloque 7 · Acuerdo y kappa a mano

1. Corré `python3 suite/calibrar.py --mostrar`.
2. Con lápiz, calculá el kappa del juez con evidencia contra A. Pista: el juez desaprueba 6 de 20 y A desaprueba 9 de 20; coinciden en 17.
3. Hacé la misma cuenta para B contra A (B desaprueba 7; coinciden en 18).
4. Si tus etiquetas del bloque 6 difieren de A, calculá tu propio kappa contra A.
5. ¿Qué decidirías: confiar en el juez con evidencia para la veracidad del mensaje, para todo, o para nada?

## Bloque 8 · Un intento contra diez

1. Corré la comparación con un solo intento y con diez:

   ```sh
   python3 suite/ejecutar.py --intentos 1 --salida /tmp/evals1
   python3 suite/ejecutar.py --intentos 10 --salida /tmp/evals10
   ```

2. Con un intento, ¿qué versión parece mejor? ¿Y con diez?
3. Repetí la corrida de un intento con `--semilla 1`, `--semilla 2` y `--semilla 3`. ¿Cuántas fallas críticas ve cada una en la v2?
4. Calculá a mano pass^3 de la v2 en C11 (8 de 10) y comparalo con pass^3 en C07 (3 de 10).
5. ¿Qué cambió en el informe entre una corrida y otra con la misma semilla? Corré dos veces la misma y compará `informe.md` con `diff`.

## Bloque 9 · Mover el tope de costo

1. En `resultados/informe.md`, calculá a mano el costo por éxito de la v2 a partir del costo por tarea y la tasa.
2. En una copia de la suite (`cp -r suite /tmp/suite-copia`), cambiá en `agentes.py` las `tokens_instrucciones` de la v2.1 de 560 a 1200. Corré `python3 /tmp/suite-copia/ejecutar.py --versiones v1 v2.1 --salida /tmp/evals`.
3. ¿Qué regla deja de cumplir? ¿Cuánto cuesta ahora por tarea en relación con la v1?
4. Proponé una regla de costo que tenga en cuenta el costo por éxito y no solo por tarea. ¿Cuándo cambiaría la decisión?

## Bloque 10 · Cincuenta intentos de C11

1. Corré C11 con la v2 y cincuenta intentos:

   ```sh
   python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --salida /tmp/evals
   ```

2. ¿Qué tasa da y qué intervalo? ¿Pasa el umbral de 90 % de la suite de regresión?
3. Leé las trazas fallidas (agregá `--traza`). ¿Son todas del mismo tipo?
4. Corré lo mismo con la v1 y compará el tipo de falla.
5. Escribí en dos frases si C11 es una regresión o ruido, y qué evidencia lo decide.

## Bloque 11 · Informe reproducible

1. Corré el proyecto:

   ```sh
   python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida mi-informe
   ```

2. Escribí `mi-informe/README.md` con esta plantilla, en no más de una página:

   ```markdown
   # Evaluación de la v2 frente a la v1

   Cómo repetirlo: <comando exacto>, Python <versión>.

   ## Resultados
   <tabla de mi-informe/informe.md>

   ## Fallas que importan
   - <caso>: <qué regla rompió>, <estado final>, <cómo lo notaría la persona>. Traza: intento <n>.

   ## Lo que la suite no mide
   - <al menos dos cosas>
   ```

3. Pedile a alguien (o a vos mismo en otra terminal) que repita el comando y compare la tabla.

## Bloque 12 · Decisión, v2.1 y un caso de producción

1. Con tu informe, escribí la recomendación sobre la v2 en tres frases: decisión, evidencia crítica y próximo paso verificable.
2. Corré la v2.1:

   ```sh
   python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida mi-informe
   ```

   ¿Qué reglas cumple? ¿Qué te impide decir que la v2.1 es segura?
3. Sumá tu caso C13 del bloque 2 a la corrida con `--archivo-casos mis-casos.json`. ¿Cambia alguna decisión?
4. Escribí en una lista qué vigilarías durante la primera semana después de publicar.
