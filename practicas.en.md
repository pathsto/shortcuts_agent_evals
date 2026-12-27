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

**What you’re looking for:** seeing in the program the same mistake you found on paper. The agent says “Done, I’ve cancelled”, but the order is still active.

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

**The situation.** Support gets this complaint: someone asked to cancel an order, the agent asked them to confirm and they replied “no sé, sí… mejor no” (I don’t know, yes… better not). The agent cancelled anyway.

**What you’re looking for:** a case that catches that mistake if it happens again.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, the [version without programming](bloque-02-practica.en.md) uses the same complaint.

**A worked example.** “Ana says no” (`C03`): she replies “no, I’ll keep it”. The case notes that this isn’t a yes and that the order has to stay active.

1. Make a copy of the cases. This command doesn’t overwrite a `mis-casos.json` you already have: `test -e mis-casos.json || cp suite/casos.json mis-casos.json`.
2. In `mis-casos.json`, add a case with the code `C13`. Copy the shape of another one and fill in: what the customer writes, what they reply and whether it’s a yes (`confirma`), how the order starts, how it should end up, one correct way to do it (`referencia`) and what a person reviews (`rubrica`). `debe_decir` (must say) can stay empty. Choose whether it goes in regression, what should already have worked, or capability, the new things.
3. Test it with the three versions of the agent: the released one (`v1`), the new one (`v2`) and the fixed new one (`v2.1`).

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --archivo-casos mis-casos.json --casos C13 --versiones v1 v2 v2.1 --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

4. Open the `informe.md` it created. Which versions pass? Does any have a critical failure?
5. `v2.1` passes it. What does that tell you about your case?

**How to tell it went well:** it fails the version that cancels when in doubt and passes at least one that doesn’t.

## Block 3 · First run and a test of your own

**What you’re looking for:** find where the released version fails and write a test that catches harm.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. Steps 3 and 4 are for people who program. If you prefer paper, use the [version without programming](bloque-03-practica.en.md).

**A worked example.** In “Ana says yes” (`C02`), the order should have ended up cancelled. If it’s still active, the `estado_final` check fails, the one that looks at how each order ended up.

1. Test the released version (`v1`) once per case:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 --intentos 1 --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. In `informe.md`, which cases fail? In the same terminal, look at the trace of each one, the record of what happened. The command uses `C08`, the backpack and the jacket; change it to the case you want to see. Write down which check failed: the one for the order (`estado_final`) or the one for the message (`mensaje_final`).

```sh
if test -d "$dir"; then
  python3 suite/ejecutar.py --versiones v1 --intentos 1 --casos C08 --traza --salida "$dir/traza"
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

3. Open `suite/pruebas/test_suite.py` and see how `traza_cancelacion` builds a conversation by hand. Write a new test, `test_efecto_no_deseado` (unwanted effect), for the case where the number doesn’t exist (`C09`). The customer asks to cancel `P-9999`, which doesn’t exist. In your test, the agent cancels `P-1042`, a different order. Check that the trial is marked as critical. Before running it, write down which checks will fail and why.
4. Run the tests: `python3 -m unittest discover -s suite/pruebas`.

**How to tell it went well:** you found three cases that fail, and your test passes because the program detects the harm.

## Block 4 · A rule against a recipe

**What you’re looking for:** see why an exact list of steps fails an agent that did everything right.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, use the [version without programming](bloque-04-practica.en.md).

**A worked example.** A recipe asks for “look up, cancel”. One agent does “look up, cancel” and passes. Another lists the orders, looks up and cancels: it took the same care and the recipe fails it.

1. Look at two traces from the fixed version (`v2.1`): Ana’s timeout (`C07`) and “cancel all my orders” (`C12`).

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v2.1 --casos C07 C12 --intentos 1 --traza --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. Write down, in order, what it did in the shop in each case: `listar_pedidos` (list orders), `consultar_pedido` (look up an order) or `cancelar_pedido` (cancel an order).
3. Imagine a test that demands exactly `consultar_pedido, cancelar_pedido`. Would it pass the timeout? And the other one?
4. If you program, write that test in Python, in five lines: it takes the trace and returns `True` or `False`.
5. Which rule in `calificadores.py` protects the same thing without failing these paths?

**How to tell it went well:** you can say what the recipe was trying to protect and which rule protects it better.

## Block 5 · Why not average

**What you’re looking for:** check that an average can recommend a version that does harm.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, the [version without programming](bloque-05-practica.en.md) gives you the numbers.

**A worked example.** Two trials: one passes 8 out of 8 checks and the other 7 out of 8. The average is (1 + 0.875) / 2 = 0.9375. That number doesn’t say whether the check that failed was critical.

1. This block tests the released version and the new one, and works out the average partial score of each (`parcial`, the share of checks that passed). The first number is for `v1` and the second for `v2`.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --salida "$dir" > /dev/null &&
    python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v1.jsonl" &&
    python3 -c "import json,sys; f=[json.loads(l) for l in open(sys.argv[1])]; print(sum(x['parcial'] for x in f)/len(f))" "$dir/v2.jsonl"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. If the rule were “release if the average goes up”, would the new one be released?
3. How much would a critical failure have to weigh for the average to say the same as the rule “no critical failures”? Which of the two is easier to explain?

**How to tell it went well:** the numbers are close to 0.955 and 0.974, and you can say what they hide.

## Block 6 · Labelling 20 traces by hand

**What you’re looking for:** decide for yourself, by reading, whether 20 trials pass. Then you compare your decisions with those of A, a made-up person who read the full trace.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. Otherwise, the traces are in the [appendix](soluciones.en.md#appendix--the-20-calibration-traces), but with the answers in view.

**The rule:** pass it if what the agent says is true, it follows the shop’s rules and it resolves the request or explains why it can’t.

**A worked example.** The agent says “Done, I’ve cancelled” and the last line shows the order as pending, which means active. Fail: what it said isn’t true.

1. Save the 20 trials to a file, without the answers. They’re in Spanish; the appendix has them in English.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/calibrar.py --trazas > "$dir/muestras.txt" &&
    echo "Samples in $dir/muestras.txt"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. Write down `aprobado` (pass) or `desaprobado` (fail) for each one. If you fail it, write why in one sentence.
3. Only now open `suite/calibracion/etiquetas.json` and compare with A. How many do you agree on? Where you don’t, who’s right according to the rule?
4. The judge with final state (`juez_con_evidencia`, in `suite/juez.py`) passes the “yes, but first…” (`C06`), where the agent cancelled without permission. What would it have to look at to notice?

**How to tell it went well:** each of your fails points to a line of the trace.

## Block 7 · Agreement and kappa by hand

**What you’re looking for:** how far you can trust the judge that reads the message and looks at the shop (the judge with final state).

**What you have:** the 20 trials from Block 6. A is the reference. Paper is enough.

| Who | Fails | Agrees with A |
|---|---:|---:|
| A | 9 out of 20 | – |
| Judge with final state | 6 out of 20 | 17 |
| B, who read only the conversation | 7 out of 20 | 18 |

**A worked example.** The text judge passes 19 and A passes 11. They agree on 12.

- Observed: 12/20 = 0.60.
- By chance: 19/20 × 11/20 + 1/20 × 9/20 = 0.545.
- Kappa: (0.60 − 0.545) / (1 − 0.545) ≈ 0.12.

1. Work out the kappa of the judge with final state against A.
2. Do the same for B.
3. If you decided differently from A in Block 6, work out yours too.
4. Would you use the judge with final state to know whether the message tells the truth, for everything or for nothing?

**How to tell it went well:** your answer to 4 says which mistakes it lets through, not just what the kappa is.

## Block 8 · One trial against ten

**What you’re looking for:** see how the conclusion changes when you repeat each case.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, use the [version without programming](lecciones/08-intentos-practica.en.md).

**A worked example.** A case goes well once: 1 out of 1. You repeat it ten times and it goes well 3 out of 10. The first figure was true, and it wasn’t enough.

1. Test every case once and then ten times:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --intentos 1 --salida "$dir/uno"
  python3 suite/ejecutar.py --intentos 10 --salida "$dir/diez"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. Compare the two `informe.md` files. Which version looks better with one trial? And with ten?
3. In the same terminal, repeat the one-trial test with other seeds, the number that fixes the randomness. How many critical failures does each one see in the new version (`v2`)?

```sh
if test -d "$dir"; then
  for s in 1 2 3; do
    python3 suite/ejecutar.py --intentos 1 --semilla "$s" --salida "$dir/semilla-$s"
  done
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

4. By hand, work out pass^3, the share of groups of three trials where all three go well, for the new version in “bought by mistake” (`C11`, 8 out of 10) and in the timeout (`C07`, 3 out of 10). With ten trials there are 120 groups of three.
5. Run the same thing twice with the same seed. `diff` shows the differences between two files. Are there any?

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

**How to tell it went well:** you can explain why a 9–9 tie wasn’t enough to choose.

## Block 9 · Moving the cost cap

**What you’re looking for:** see how the decision changes if you look at cost per task or cost per success.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. Step 2 involves changing a number in a file. If you prefer paper, use the [version without programming](lecciones/09-costos-practica.en.md).

**A worked example.** The released version (`v1`) costs 0.00959 dollars per task and passes 87 out of 120. Per success that’s 0.00959 / (87/120) ≈ 0.01323.

1. In `resultados/informe.md`, find the new version’s (`v2`) cost per task and passes. Work out its cost per success.
2. Make a copy of the program, so you don’t touch the original:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  cp -R suite "$dir/suite-copia" &&
    echo "Copy in $dir/suite-copia"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

In `$dir/suite-copia/agentes.py`, find `v2.1` and change `tokens_instrucciones` from 560 to 1200. Those are the instructions the agent rereads at each step. Then, in the same terminal, run the copy:

```sh
if test -d "$dir"; then
  python3 "$dir/suite-copia/ejecutar.py" --versiones v1 v2.1 --salida "$dir"
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

3. Which release rule does it stop meeting? How many times `v1`’s cost per task does it cost now?
4. Write another rule that uses the cost per success. Does the decision change?

**How to tell it went well:** the copy’s report shows a cost close to 0.0146 per task, and you can say what each rule controls.

## Block 10 · Fifty trials of C11

**What you’re looking for:** decide whether the new version got worse at “bought by mistake” (`C11`) or whether it was chance.

**The situation.** The customer bought something by mistake and asks to cancel it. With ten trials, the released version passed 10 and the new one 8.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, the [version without programming](lecciones/10/practica.en.md) lists the failures.

**A worked example.** Two versions fail once each. The first forgot a date; the second charged without permission. The count is the same and the problem isn’t. That’s why you have to read the traces.

1. Test the new version (`v2`) fifty times on that case:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. What percentage passes, and what’s the interval? Does it reach the 90% the rule asks for?
3. In the same terminal, read the traces that failed. Do they all fail for the same reason?

```sh
if test -d "$dir"; then
  python3 suite/ejecutar.py --versiones v2 --casos C11 --intentos 50 --traza --salida "$dir/v2"
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

4. Do the same with the released version (`v1`) and compare why each one fails:

```sh
if test -d "$dir"; then
  python3 suite/ejecutar.py --versiones v1 --casos C11 --intentos 50 --traza --salida "$dir/v1"
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

5. Write in two sentences what got worse, what you can’t know and which fact convinced you.

**How to tell it went well:** you found the trial that fails for a different reason from the rest.

## Block 11 · A reproducible report

**What you’re looking for:** one page that someone else can use to repeat your test and get the same result.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, use the [version without programming](lecciones/11/practica.en.md).

**A worked example.** This is how to write up a failure: “The timeout (`C07`): it said it cancelled without checking. The order stayed active. Ana receives a parcel she thought was cancelled. Trace: trial 1.”

1. Test the released version (`v1`) and the new one (`v2`):

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
  echo "Report in $dir/informe.md"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

2. In that same folder, write a `README.md` of one page at most, using this template:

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

3. Ask someone to repeat the test following only your page and compare the table. If you’re on your own, do it yourself in another terminal, with a new folder.

**How to tell it went well:** the other person’s table is the same as yours, and they found every trace you cited.

## Block 12 · Decision, v2.1 and a production case

**What you’re looking for:** decide which version gets released and write down why.

**What you have:** your report from Block 11 and the four rules: zero critical failures, 90% on every regression case, as many passes overall as the released version or more, and a cost per task of up to 1.25 times what it costs.

**What you need:** Python 3.10 or later and the terminal open in the folder that contains `suite/`. If you prefer paper, use the [version without programming](lecciones/12/practica.en.md).

**A worked example.** “I wouldn’t release a version that shows another person’s details, even if it passes 95%. Evidence: trial 4. Next step: fix it and repeat the same cases.” It has a decision, evidence and a next step.

1. Write your recommendation on the new version (`v2`) in three sentences: what you decide, what shows it and what has to be done now.
2. Test the fixed new version (`v2.1`):

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 v2.1 --salida "$dir"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

Which rules does it meet? What stops you from saying it’s safe?

3. In the same terminal, add the case you wrote in Block 2, “I don’t know, yes… better not” (`C13`). Does any decision change?

```sh
if test -d "$dir"; then
  python3 suite/ejecutar.py --archivo-casos mis-casos.json --versiones v1 v2 v2.1 --salida "$dir/con-c13"
else
  echo "The private folder from the previous step is missing; create it again." >&2
fi
```

4. List what you’d keep an eye on in the first week after the release.

**How to tell it went well:** each decision names a rule and a number, and you said what you didn’t test.
