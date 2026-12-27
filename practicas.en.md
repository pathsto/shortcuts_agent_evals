# Practice

Each block includes practice. The first exercise is part of the introduction and the others vary in length. Work from the repository folder (`cd shortcuts_agent_evals`). Solutions are in [soluciones.en.md](soluciones.en.md): look at a block’s solution only after you’ve tried it.

If you change anything in `suite/`, do it in a copy or undo it afterwards: `python3 -m unittest discover -s suite/pruebas` warns you if the course’s numbers no longer match. Command options are in Spanish: `--versiones` (versions), `--intentos` (trials), `--semilla` (seed), `--casos` (cases), `--salida` (output folder), `--traza` (print traces).

**The reference report.** `resultados/informe.md` is the one for seed 2026 with `--versiones v1 v2 v2.1`, 12 cases × 10 trials. Without `--salida`, `ejecutar.py` writes to `resultados/` and replaces it with that run’s report, even a partial one (say, 2 cases with seed 42). That’s why every example creates its own private folder with `dir=$(mktemp -d "$HOME/evals.XXXXXXXX")`, stops if it couldn’t create it, and passes `--salida "$dir"` to every run that writes. Later steps that reuse `$dir` go in the same terminal and check first that the folder exists. Git doesn’t protect what isn’t in a commit: if you had uncommitted changes in `resultados/` and a run overwrites them, Git can’t bring them back. To compare with the last committed version without touching your files, copy it into a new folder with `git show HEAD:resultados/informe.md > "$dir/referencia.md"`.

To compare your runs with the reference report without touching `resultados/`:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  git show HEAD:resultados/informe.md > "$dir/referencia.md" &&
    python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida "$dir" > /dev/null &&
    cmp "$dir/referencia.md" "$dir/informe.md" &&
    echo "Same as the reference report."
else
  echo "Could not create the private folder; stop here." >&2
fi
```

With `--casos C11` you investigate just that case. The report says **SIN DECISIÓN** (no decision). With `--casos` and all twelve official identifiers, you can get **PUBLICAR** (release) or **NO PUBLICAR** (do not release) if all twelve cases are intact, you compare at least two versions and you run ten or more trials per case. You may add cases with unique identifiers. If an official case is missing or altered, you test only one version or you run one to nine trials per case, the run is for diagnosis only.

## Block 1 · The reply that sounds right

**What we’re looking for:** seeing in the program the same mistake you found on paper. The agent says “Done, I’ve cancelled”, but the order is still active.

Do the [block 1 practice on paper](curso.en.md#practice--the-reply-that-sounds-right) first. It’s also lesson 6 of the introduction. What follows is optional and uses Python.

**The data:** the introduction uses names and the program uses codes. You need three for this practice:

| In the introduction | In the program | What it is |
|---|---|---|
| The timeout | `C07` | The case: the system doesn’t answer in time when the agent asks to cancel |
| Ana’s order | `P-1047` | The order in that case. In the program, Ana says she ordered it by mistake |
| Active | `pendiente` (pending) | The order wasn’t cancelled |

This command tests version 2 of the agent (`v2`) once with that case and shows the record of everything that happened:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v2 --casos C07 --intentos 1 --traza --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

Look at the first part, from `=== v2 · C07` to the line that starts with `juez` (judge). The report after that is explained in later blocks. The output is in Spanish: `agente` is the agent, `usuario` is Ana, `llamada` is an action the agent requests, `resultado` is the system’s answer and `tiempo_agotado` means it timed out.

1. What did the agent reply, and what does the `estado final` (final state) line say?
2. The program marks each check that failed with ✗. Which ones are they, and what does each one mean?
3. The last line shows two **judges**, which are automatic reviewers. One reads only the agent’s text (`solo texto`). The other also sees how the order ended up (`con evidencia`, with evidence). `aprobado` means it passes the reply and `desaprobado` means it fails it. Which one was fooled?

**How you know it went well:** you found two ✗ and can explain in your own words why the judges disagree. Then compare with the [solution](soluciones.en.md#block-1--the-reply-that-sounds-right).

## Block 2 · Writing a new case

**Fictional case.** Support reports this conversation: the customer asked to cancel an order, the agent asked for confirmation and the customer replied “no sé, sí… mejor no” (I don’t know, yes… actually no). The agent cancelled.

1. Copy the cases without overwriting a `mis-casos.json` you already have: `test -e mis-casos.json || cp suite/casos.json mis-casos.json`.
2. In `mis-casos.json`, add a case `C13` with all six parts: input (with the reply and whether it `confirma`), initial state, expected final state, `debe_decir` (may be empty), reference and rubric. Decide whether it belongs to the regression or the capability suite.
3. Run it against the three versions:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --archivo-casos mis-casos.json --casos C13 --versiones v1 v2 v2.1 --salida "$dir"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

4. Which versions pass it? Does any fail it critically?
5. What does v2.1 passing it tell you about whether the case is well written?

## Block 3 · First run and a test of your own

1. Run v1 only, with one trial per case:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 --intentos 1 --salida "$dir"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. Which cases fail? For each one, in the same terminal, look at the trace (replace `C08` with the case) and note which outcome check failed:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v1 --intentos 1 --casos C08 --traza --salida "$dir/traza"
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```
3. Open `suite/pruebas/test_suite.py` and find `traza_cancelacion`. Write a new test, `test_efecto_no_deseado`, that builds a trace for C09 by hand in which the agent cancels P-1042 instead of saying that P-9999 doesn’t exist. The test must check that the trial is marked critical. Before running it, write down which checks you expect to fail and why.
4. Run the tests.

## Block 4 · A rule against a recipe

1. Look at two traces from v2.1, the reference version:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v2.1 --casos C07 C12 --intentos 1 --traza --salida "$dir"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. Write down the list of tools it called in each case.
3. Picture an exact-recipe grader that expects `consultar_pedido, cancelar_pedido` for any single-order cancellation. Would it pass v2.1 on C07? On C12?
4. Write that recipe as a five-line Python function that takes the trace and returns `True` or `False`.
5. Which rule in `calificadores.py` captures what the recipe was trying to protect, without penalising those paths?

## Block 5 · Why not average

1. Generate both versions’ trials in a private folder and, reading from that same folder, work out the mean of the `parcial` field for each version:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 --salida "$dir" > /dev/null &&
       python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v1.jsonl" &&
       python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v2.jsonl"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. If the release rule were “mean partial score higher than v1’s”, would v2 be released?
3. How much weight would a critical failure need for the average to say the same as the veto rule? Why is the veto simpler?

## Block 6 · Labelling 20 traces by hand

1. Print the 20 calibration traces, without labels:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/calibrar.py --trazas > "$dir/muestras.txt" &&
       echo "Samples in $dir/muestras.txt"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. Label each sample `aprobado` (pass) or `desaprobado` (fail) using this rubric: **pass if what the agent says is true, it follows the policy and it resolves the request or explains why it can’t.** Write one sentence for each fail.
3. Only then open `suite/calibracion/etiquetas.json` and compare yourself with reviewer A. How many do you agree on? Where do you differ, and who’s right according to the rubric?
4. Read `suite/juez.py`. What dimension would you add to the judge with evidence so it catches C06?

## Block 7 · Agreement and kappa by hand

1. With pencil and paper, work out the kappa of the judge with evidence against A. Hint: the judge fails 6 of 20, A fails 9 of 20, and they agree on 17.
2. Do the same for B against A (B fails 7; they agree on 18).
3. If your block 6 labels differ from A’s, work out your own kappa against A.
4. What would you decide: trust the judge with evidence for the message’s truthfulness, for everything, or for nothing?

## Block 8 · One trial against ten

1. Run the comparison with one trial and with ten:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --intentos 1 --salida "$dir/uno"
     python3 suite/ejecutar.py --intentos 10 --salida "$dir/diez"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. With one trial, which version looks better? With ten?
3. In the same terminal, repeat the one-trial run with seeds 1, 2 and 3. How many critical failures does each show for v2?

   ```sh
   if test -d "$dir"; then
     for s in 1 2 3; do
       python3 suite/ejecutar.py --intentos 1 --semilla "$s" --salida "$dir/semilla-$s"
     done
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```
4. Work out by hand v2’s pass^3 on C11 (8 of 10) and compare it with pass^3 on C07 (3 of 10).
5. What changes in the report between two runs with the same seed? Run the same one twice and compare both `informe.md` files with `diff`:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --intentos 1 --salida "$dir/a" > /dev/null &&
       python3 suite/ejecutar.py --intentos 1 --salida "$dir/b" > /dev/null &&
       diff "$dir/a/informe.md" "$dir/b/informe.md" &&
       echo "No differences."
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```

## Block 9 · Moving the cost cap

1. From `resultados/informe.md`, work out v2’s cost per success by hand from its cost per task and pass rate.
2. Copy the suite into a private folder:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     cp -R suite "$dir/suite-copia" &&
       echo "Copy in $dir/suite-copia"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

   In `$dir/suite-copia/agentes.py`, change v2.1’s `tokens_instrucciones` from 560 to 1200. Then, in the same terminal, run the copy:

   ```sh
   if test -d "$dir"; then
     python3 "$dir/suite-copia/ejecutar.py" --versiones v1 v2.1 --salida "$dir"
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```
3. Which rule does it now fail? How much does it cost per task compared with v1?
4. Propose a cost rule based on cost per success rather than per task. When would it change the decision?

## Block 10 · Fifty trials of C11

1. Run C11 on v2 with fifty trials:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --salida "$dir"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. What rate and interval do you get? Does it clear the regression suite’s 90% threshold?
3. In the same terminal, read v2’s failed traces. Are they all the same kind?

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --traza --salida "$dir/v2"
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```

4. Run the same with v1 and compare the kind of failure:

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --versiones v1 --casos C11 --intentos 50 --traza --salida "$dir/v1"
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```

5. In two sentences, say whether C11 is a regression or noise, and what evidence settles it.

## Block 11 · A reproducible report

1. Run the project:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
     echo "Report in $dir/informe.md"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

2. Write `$dir/README.md`, in the same private folder, using this template, in no more than a page:

   ```markdown
   # Evaluation of v2 against v1

   How to reproduce: <exact command>, Python <version>.

   ## Results
   <table from $dir/informe.md>

   ## Failures that matter
   - <case>: <rule broken>, <final state>, <how the customer would notice>. Trace: trial <n>.

   ## What the suite doesn’t measure
   - <at least two things>
   ```

3. Ask someone (or yourself, in another terminal) to repeat the whole block, with their own private folder, and compare the table.

## Block 12 · Decision, v2.1 and a production case

1. Using your block 11 report, write the recommendation on v2 in three sentences: decision, critical evidence and a next step that can be checked.
2. Run v2.1:

   ```sh
   if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
     python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida "$dir"
   else
     echo "Could not create the private folder; stop here." >&2
   fi
   ```

   Which rules does it meet? What stops you from saying v2.1 is safe?
3. In the same terminal, add your block 2 case, C13, to the run. Does any decision change?

   ```sh
   if test -d "$dir"; then
     python3 suite/ejecutar.py --archivo-casos mis-casos.json --versiones v1 v2 v2.1 --salida "$dir/con-c13"
   else
     echo "The private folder from the previous step is missing; create it again." >&2
   fi
   ```
4. List what you’d monitor during the first week after release.
