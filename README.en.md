# Evaluating agents

[Español](README.md) · A [Paths To](https://pathsto.org) shortcut · **Draft**

How do you know whether an agent did what it says, and whether a new version is ready to release? Three hours in 12 blocks of 15 minutes, for beginners. Block 1 is a 15-minute introduction with no code. The rest builds and runs an evaluation suite on two simulated versions of a fictional shop agent that cancels orders only after confirmation, and ends with a justified release decision.

- **To read straight through:** [curso.en.md](curso.en.md) ([Spanish](curso.md)).
- **To practise:** [practicas.en.md](practicas.en.md), then [soluciones.en.md](soluciones.en.md).
- **In the app:** [INICIO.en.md](INICIO.en.md) and the 18 lessons in `unidades/`.

## Requirements

Python 3.10 or later. No installs, accounts, paid APIs, Docker or database. Node.js 24 only if you want to validate the lesson format.

```sh
cd shortcuts_agent_evals
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --salida "$dir"   # v1 against v2, 12 cases × 10 trials
  python3 suite/calibrar.py --mostrar          # judges against human labels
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

`ejecutar.py` only writes **PUBLICAR** (release) or **NO PUBLICAR** (don’t release) when it compares at least two versions on all 12 official cases, intact, with at least 10 trials per case. You may add your own cases. The official cases are checked against a fixed reference in the code (`HUELLAS_OFICIALES`, one SHA-256 fingerprint per case), not against `suite/casos.json`: dropping, changing or prepending a case in that file isn’t enough to release. A run with `--casos`, with an official case missing or not matching, with `--intentos` below 10 or with a single version ends in **SIN DECISIÓN** (no decision): it’s for diagnosis and never authorises a release. A file with repeated IDs, an unknown case in `--casos`, or `--intentos` or `--k` below 1 are errors.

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

From the repository folder, with a fresh copy of the app in a private folder, at the same commit `pathsto/atajos` uses. The block doesn’t reuse or touch any existing folder, such as `../app`: each step runs only if the previous one worked, and if any of them fails (creating the folder, cloning, pinning the commit, installing or validating) the block ends with a non-zero status without running the rest.

```sh
(
  app=$(mktemp -d "$HOME/pathsto-app.XXXXXXXX") &&
    git clone https://github.com/pathsto/app.git "$app" &&
    git -C "$app" checkout b8ac990f4106f25ac7a8d11e0c0bddaed6975a3e &&
    (cd "$app" && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund) &&
    node tools/validar.mjs "$app" &&
    echo "Format OK. The app is in $app"
)
```

The validator applies the shortcuts repo’s rules (complete Spanish and English, 2 or 3 minutes and one question per lesson) and also checks that the introduction adds up to 15 minutes. After reviewing both versions of a text, `node tools/huellas.mjs <app folder>` updates the `original` fingerprints, using the folder the block printed. That folder isn’t deleted automatically; remove it by hand when you no longer need it.

## Before release

This repository is `pathsto/shortcuts_agent_evals`, and the `repo` field in `capsulas.json` points here. `.github/workflows/validar.yml` validates the format with the app (the same commit as `pathsto/atajos`) and runs the suite’s tests on every pull request. Still to do:

1. Review the sources (fill in `revisado`) and the lessons before setting `estado` to `publicada`.
2. Decide on a code licence: everything is currently under CC BY-SA 4.0, as in `pathsto/atajos`. If a software licence is preferred for `suite/` and `tools/`, decide before release.

## Shared changes other repositories would need

None have been made. To also list the shortcut in `pathsto/atajos`:

- `atajos.json`: an entry `{ "id": "evals-agentes", "carpeta": "evals-agentes", "estado": "borrador", "titulo": "Evaluar agentes" }`.
- `atajos.en.json`: `"evals-agentes": { "titulo": "Evaluating agents" }` and the index’s new `original` fingerprint.
- `README.md` and `README.en.md`: a line in the list of shortcuts.
- The atajos `tools/validar.mjs` requires `repo: "pathsto/atajos"`; either change `repo` in `capsulas.json` or allow other repos.

For the app to show it as a course of its own: a line under `capsulas` in `pathsto/app`’s `caminos.json` with `"repo": "pathsto/shortcuts_agent_evals"`.

Original material is available under [CC BY-SA 4.0](LICENSE). Linked works retain their own licences.
