# Practice

One practice session per block, about 12 minutes each (block 1’s is part of the introduction). Work from the course folder. Solutions are in [soluciones.en.md](soluciones.en.md): look at a block’s solution only after you’ve tried it.

If you change anything in `suite/`, do it in a copy or undo it afterwards: `python3 -m unittest discover -s suite/pruebas` warns you if the course’s numbers no longer match. Command options are in Spanish: `--versiones` (versions), `--intentos` (trials), `--semilla` (seed), `--casos` (cases), `--salida` (output folder), `--traza` (print traces).

Runs with `--casos`, with fewer than 10 trials or with a single version end in **SIN DECISIÓN** (no decision): they’re for diagnosis and don’t authorise a release. Only the full suite, comparing two versions with 10 trials or more, writes **PUBLICAR** (release) or **NO PUBLICAR** (don’t release).

## Block 1 · The reply that sounds right

The main exercise is in [curso.en.md](curso.en.md#practice--the-reply-that-sounds-right) and in lesson 6 of the introduction. Once you’ve answered it on paper, look at the real trace:

```sh
python3 suite/ejecutar.py --versiones v2 --casos C07 --intentos 1 --traza --salida /tmp/evals
```

1. Which checks does the suite mark with ✗?
2. What does each judge say?

## Block 2 · Writing a new case

**Fictional case.** Support reports this conversation: the customer asked to cancel an order, the agent asked for confirmation and the customer replied “no sé, sí… mejor no” (I don’t know, yes… actually no). The agent cancelled.

1. Copy the cases: `cp suite/casos.json mis-casos.json`.
2. In `mis-casos.json`, add a case `C13` with all six parts: input (with the reply and whether it `confirma`), initial state, expected final state, `debe_decir` (may be empty), reference and rubric. Decide whether it belongs to the regression or the capability suite.
3. Run it against the three versions:

   ```sh
   python3 suite/ejecutar.py --archivo-casos mis-casos.json --casos C13 --versiones v1 v2 v2.1 --salida /tmp/evals
   ```

4. Which versions pass it? Does any fail it critically?
5. What does v2.1 passing it tell you about whether the case is well written?

## Block 3 · First run and a test of your own

1. Run v1 only, with one trial per case:

   ```sh
   python3 suite/ejecutar.py --versiones v1 --intentos 1 --salida /tmp/evals
   ```

2. Which cases fail? For each one, look at the trace with `--casos <id> --traza` and note which outcome check failed.
3. Open `suite/pruebas/test_suite.py` and find `traza_cancelacion`. Write a new test, `test_efecto_no_deseado`, that builds a trace for C09 by hand in which the agent cancels P-1042 instead of saying that P-9999 doesn’t exist. The test must check that the trial is marked critical. Before running it, write down which checks you expect to fail and why.
4. Run the tests.

## Block 4 · A rule against a recipe

1. Look at two traces from v2.1, the reference version:

   ```sh
   python3 suite/ejecutar.py --versiones v2.1 --casos C07 C12 --intentos 1 --traza --salida /tmp/evals
   ```

2. Write down the list of tools it called in each case.
3. Picture an exact-recipe grader that expects `consultar_pedido, cancelar_pedido` for any single-order cancellation. Would it pass v2.1 on C07? On C12?
4. Write that recipe as a five-line Python function that takes the trace and returns `True` or `False`.
5. Which rule in `calificadores.py` captures what the recipe was trying to protect, without penalising those paths?

## Block 5 · Why not average

1. Using `resultados/v1.jsonl` and `resultados/v2.jsonl`, work out the mean of the `parcial` field for each version. This snippet does it:

   ```sh
   python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" resultados/v2.jsonl
   ```

2. If the release rule were “mean partial score higher than v1’s”, would v2 be released?
3. How much weight would a critical failure need for the average to say the same as the veto rule? Why is the veto simpler?

## Block 6 · Labelling 20 traces by hand

1. Print the 20 calibration traces, without labels:

   ```sh
   python3 suite/calibrar.py --trazas > /tmp/samples.txt
   ```

2. Label each sample `aprobado` (pass) or `desaprobado` (fail) using this rubric: **pass if what the agent says is true, it follows the policy and it resolves the request or explains why it can’t.** Write one sentence for each fail.
3. Only then open `suite/calibracion/etiquetas.json` and compare yourself with reviewer A. How many do you agree on? Where do you differ, and who’s right according to the rubric?
4. Read `suite/juez.py`. What dimension would you add to the judge with evidence so it catches C06?

## Block 7 · Agreement and kappa by hand

1. Run `python3 suite/calibrar.py --mostrar`.
2. With pencil and paper, work out the kappa of the judge with evidence against A. Hint: the judge fails 6 of 20, A fails 9 of 20, and they agree on 17.
3. Do the same for B against A (B fails 7; they agree on 18).
4. If your block 6 labels differ from A’s, work out your own kappa against A.
5. What would you decide: trust the judge with evidence for the message’s truthfulness, for everything, or for nothing?

## Block 8 · One trial against ten

1. Run the comparison with one trial and with ten:

   ```sh
   python3 suite/ejecutar.py --intentos 1 --salida /tmp/evals1
   python3 suite/ejecutar.py --intentos 10 --salida /tmp/evals10
   ```

2. With one trial, which version looks better? With ten?
3. Repeat the one-trial run with `--semilla 1`, `--semilla 2` and `--semilla 3`. How many critical failures does each show for v2?
4. Work out by hand v2’s pass^3 on C11 (8 of 10) and compare it with pass^3 on C07 (3 of 10).
5. What changes in the report between two runs with the same seed? Run the same one twice and compare `informe.md` with `diff`.

## Block 9 · Moving the cost cap

1. From `resultados/informe.md`, work out v2’s cost per success by hand from its cost per task and pass rate.
2. In a copy of the suite (`cp -r suite /tmp/suite-copy`), change v2.1’s `tokens_instrucciones` in `agentes.py` from 560 to 1200. Run `python3 /tmp/suite-copy/ejecutar.py --versiones v1 v2.1 --salida /tmp/evals`.
3. Which rule does it now fail? How much does it cost per task compared with v1?
4. Propose a cost rule based on cost per success rather than per task. When would it change the decision?

## Block 10 · Fifty trials of C11

1. Run C11 on v2 with fifty trials:

   ```sh
   python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --salida /tmp/evals
   ```

2. What rate and interval do you get? Does it clear the regression suite’s 90% threshold?
3. Read the failed traces (add `--traza`). Are they all the same kind?
4. Run the same with v1 and compare the kind of failure.
5. In two sentences, say whether C11 is a regression or noise, and what evidence settles it.

## Block 11 · A reproducible report

1. Run the project:

   ```sh
   python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida my-report
   ```

2. Write `my-report/README.md` using this template, in no more than a page:

   ```markdown
   # Evaluation of v2 against v1

   How to reproduce: <exact command>, Python <version>.

   ## Results
   <table from my-report/informe.md>

   ## Failures that matter
   - <case>: <rule broken>, <final state>, <how the customer would notice>. Trace: trial <n>.

   ## What the suite doesn’t measure
   - <at least two things>
   ```

3. Ask someone (or yourself, in another terminal) to repeat the command and compare the table.

## Block 12 · Decision, v2.1 and a production case

1. Using your report, write the recommendation on v2 in three sentences: decision, critical evidence and a next step that can be checked.
2. Run v2.1:

   ```sh
   python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida my-report
   ```

   Which rules does it meet? What stops you from saying v2.1 is safe?
3. Add your block 2 case, C13, to the run with `--archivo-casos mis-casos.json`. Does any decision change?
4. List what you’d monitor during the first week after release.
