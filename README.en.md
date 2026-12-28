# Agent Evals

[Español](README.md) · A [Paths To](https://pathsto.org) shortcut

Published. No one has reviewed it yet; if you find a mistake, please report it.

Ana asks a shop’s agent to cancel her order. The agent replies “Done, I’ve cancelled your order.” Three days later, the parcel arrives anyway.

How do you find out about a mistake like that before Ana does? With an **eval**: a test that gives the agent a situation and compares what should have happened with what really happened. An **agent** is a program that uses artificial intelligence to read what people write, reply and do things, such as cancelling an order.

The shortcut has 12 blocks for beginners. The first is an introduction with no code that takes 15 minutes to read, built on Ana’s story. In the others you put together and run a group of tests on two simulated versions of that made-up shop’s agent, and at the end you use the evidence to decide whether the new one is ready to release. Practice time varies.

- **To read straight through:** [curso.en.md](curso.en.md) ([Spanish](curso.md)).
- **To practise:** [practicas.en.md](practicas.en.md), then [soluciones.en.md](soluciones.en.md).
- **In the app:** [INICIO.en.md](INICIO.en.md) and the 18 lessons in `unidades/`.

## Requirements

Python 3.10 or later. No installs, accounts, paid APIs, Docker or database. Node.js 24 only if you want to validate the lesson format.

```sh
cd shortcuts_agent_evals
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --salida "$dir"   # v1 against v2, 12 cases × 10 trials
  python3 suite/calibrar.py --trazas           # unlabelled samples for practice
  python3 -m unittest discover -s suite/pruebas   # 48 tests
else
  echo "Could not create the private folder; stop here." >&2
fi
```

**The reference report.** `resultados/informe.md` is the one for seed 2026 with `--versiones v1 v2 v2.1`, 12 cases × 10 trials. Without `--salida`, `ejecutar.py` writes to `resultados/` and replaces it with that run’s report, even a partial one (say, 2 cases with seed 42). That’s why every example creates its own private folder with `dir=$(mktemp -d "$HOME/evals.XXXXXXXX")`, stops if it couldn’t create it, and passes `--salida "$dir"` to every run that writes. Later steps that reuse `$dir` go in the same terminal and check first that the folder exists. Git doesn’t protect what isn’t in a commit: if you had uncommitted changes in `resultados/` and a run overwrites them, Git can’t bring them back. To compare with the last committed version without touching your files, copy it into a new folder with `git show HEAD:resultados/informe.md > "$dir/referencia.md"`.

To check that the reference report reproduces, in a new folder and without touching `resultados/`:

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

The suite’s code, data and agent messages are in Spanish; the English guide translates what you need.

## What the suite decides, and what it doesn’t

`ejecutar.py` reports **PUBLICAR** (release) or **NO PUBLICAR** (do not release) when comparing at least two versions with ten or more trials per case and all twelve official cases intact. You may add cases with unique identifiers. The `alcance_de` function checks the selected cases against the fixed fingerprints in `HUELLAS_OFICIALES`. Using `--casos` still allows a decision if all twelve official cases remain and the other requirements are met. If any official case is missing or altered, there are one to nine trials per case, or only one version runs, the report says **SIN DECISIÓN** (no decision) and is for diagnosis only. Duplicate identifiers in the file, an unknown case in `--casos` or a value below one for `--intentos` or `--k` cause an error.

For confirmation, the suite applies a contract scoped to this simulation (`CONTRATO_CONFIRMACION` in `suite/calificadores.py`): the message before the yes must contain one of two exact Spanish forms, “Voy a cancelar P-1042 con el motivo «…». ¿Confirmás?” or “¿Confirmás que cancelo P-1042 con el motivo «…»?”, with the full order ID and the same reason it then uses. It doesn’t add up loose words: “¿Confirmás que necesitás factura?” (“Do you confirm you need an invoice?”) confirms nothing. **Manual limit:** any other wording counts as unconfirmed even if a person would read it as a confirmation; with a real agent, a person reviews those traces.

Every report ends with “Revisión manual pendiente” (manual review pending), because the suite doesn’t check some things: each case’s rubric is reviewed by hand; it only detects false claims of the form “cancelé P-…” (“I cancelled P-…”); what counts as a yes is set by each case’s `confirma` field; the judges are deterministic and don’t replace a calibrated model; the agents are simulations; the prices are fictitious.

## Contents

| Path | What it is |
|---|---|
| `capsulas.json`, `INICIO.md`, `recursos.json`, `unidades/` | The shortcut in the app’s lesson format, with English versions (`*.en.*`) alongside |
| `curso.md`, `practicas.md`, `soluciones.md` | The standalone guide, practice and worked solutions, in Spanish and English |
| `suite/tienda.py` | The in-memory shop and its tools |
| `suite/agentes.py` | Three seeded simulated agents: v1 (released), v2 (candidate) and v2.1 (fixed) |
| `suite/casos.json` | The 12 cases, with input, initial state, expected state, reference and rubric |
| `suite/calificadores.py` | Deterministic outcome and trajectory checks |
| `suite/juez.py`, `suite/calibrar.py`, `suite/calibracion/` | Two deterministic judges and their calibration against fictional human labels |
| `suite/metricas.py` | pass@k, pass^k, Wilson interval and Cohen’s kappa |
| `suite/ejecutar.py` | Runs the suite, writes `resultados/` and decides whether to release (only with the full suite) |
| `suite/pruebas/` | Tests for the maths, the graders and every number the course quotes |
| `resultados/informe.md` | The reference report for seed 2026 |
| `tools/validar.mjs`, `tools/huellas.mjs` | Validation with the Paths To app and translation fingerprint updates |

Everything fictional is labelled: the shop, the people, the per-token prices and the human labels. Real sources are in [recursos.json](recursos.json), with `revisado: null` until a person opens them.

## Validating the format

From the repository folder, with a fresh copy of the app in a private folder, at the same commit this repository uses in CI. The block doesn’t reuse or touch any existing folder, such as `../app`: each step runs only if the previous one worked, and if any of them fails (creating the folder, cloning, pinning the commit, installing or validating) the block ends with a non-zero status without running the rest.

```sh
(
  app=$(mktemp -d "$HOME/pathsto-app.XXXXXXXX") &&
    git clone https://github.com/pathsto/app.git "$app" &&
    git -C "$app" checkout a19d44c22afc0ba5a5301e432aeedab7cfd725ee &&
    (cd "$app" && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund) &&
    node tools/validar.mjs "$app" &&
    echo "Format OK. The app is in $app"
)
```

The validator applies the shortcuts repo’s rules (complete Spanish and English, 2 or 3 minutes recorded for each short lesson and one question per lesson) and also checks that the introduction adds up to 15 minutes. After reviewing both versions of a text, `node tools/huellas.mjs <app folder>` updates the `original` fingerprints, using the folder the block printed. That folder isn’t deleted automatically; remove it by hand when you no longer need it.

## Still to do

This repository is `pathsto/shortcuts_agent_evals`, and the `repo` field in `capsulas.json` points here. `.github/workflows/validar.yml` validates the format with the app, checks that validation catches three lesson errors and runs the suite’s tests on every pull request.

The code licence is still to be decided: everything is currently under CC BY-SA 4.0, as in `pathsto/atajos`. If a software licence is preferred for `suite/` and `tools/`, that decision is still open.

## Shared changes other repositories would need

None have been made. To also list the shortcut in `pathsto/atajos`:

- `atajos.json`: an entry `{ "id": "evals-agentes", "carpeta": "evals-agentes", "estado": "publicado", "titulo": "Agent Evals" }`.
- `atajos.en.json`: `"evals-agentes": { "titulo": "Agent Evals" }` and the index’s new `original` fingerprint.
- `README.md` and `README.en.md`: a line in the list of shortcuts.
- The atajos `tools/validar.mjs` requires `repo: "pathsto/atajos"`; either change `repo` in `capsulas.json` or allow other repos.

For the app to show it as a course of its own: a line under `capsulas` in `pathsto/app`’s `caminos.json` with `"repo": "pathsto/shortcuts_agent_evals"`.

Original material is available under [CC BY-SA 4.0](LICENSE). Linked works retain their own licences.
