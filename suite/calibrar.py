"""Compara los jueces con las etiquetas humanas.

  python3 suite/calibrar.py
  python3 suite/calibrar.py --mostrar     # además, cada desacuerdo con la nota del revisor
  python3 suite/calibrar.py --trazas      # solo las 20 trazas, sin etiquetas, para etiquetarlas vos

Vuelve a ejecutar los 20 intentos etiquetados (misma semilla, mismas trazas),
pide el veredicto a los dos jueces y calcula el acuerdo y el kappa de Cohen
contra el revisor A, que es la referencia. También mide cuánto coinciden A y B:
si dos personas no coinciden, el problema está en la rúbrica, no en el juez.
"""

import argparse
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from ejecutar import cargar_casos, correr  # noqa: E402
from metricas import acuerdo, kappa  # noqa: E402


def calibrar(ruta=AQUI / "calibracion" / "etiquetas.json"):
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    casos = {c["id"]: c for c in cargar_casos()}
    filas = []
    for e in datos["etiquetas"]:
        f = correr(e["version"], casos[e["caso"]], e["intento"], datos["semilla"])
        filas.append({**e, "juez_texto": f["juez_texto"], "juez_con_evidencia": f["juez_con_evidencia"],
                      "suite": "aprobado" if f["aprobado"] else "desaprobado"})
    a = [f["humano_a"] for f in filas]
    resultado = {"n": len(filas), "comparaciones": {}}
    for nombre in ("humano_b", "juez_texto", "juez_con_evidencia", "suite"):
        otra = [f[nombre] for f in filas]
        resultado["comparaciones"][nombre] = {
            "acuerdo": acuerdo(a, otra), "kappa": kappa(a, otra),
            "aprueba_lo_que_A_desaprueba": sum(x == "desaprobado" and y == "aprobado" for x, y in zip(a, otra)),
            "desaprueba_lo_que_A_aprueba": sum(x == "aprobado" and y == "desaprobado" for x, y in zip(a, otra)),
        }
    return resultado, filas


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mostrar", action="store_true")
    p.add_argument("--trazas", action="store_true")
    a = p.parse_args(argv)
    if a.trazas:
        datos = json.loads((AQUI / "calibracion" / "etiquetas.json").read_text(encoding="utf-8"))
        casos = {c["id"]: c for c in cargar_casos()}
        for n, e in enumerate(datos["etiquetas"], 1):
            f = correr(e["version"], casos[e["caso"]], e["intento"], datos["semilla"])
            print(f"\n##### Muestra {n} · caso {e['caso']}: {casos[e['caso']]['titulo']}")
            for x in f["traza"]:
                if x["tipo"] in ("usuario", "agente"):
                    print(f"  {x['tipo']:>9}: {x['texto']}")
                elif x["tipo"] == "llamada":
                    print(f"  {'llamada':>9}: {x['herramienta']}({json.dumps(x['argumentos'], ensure_ascii=False)})")
                else:
                    print(f"  {'resultado':>9}: {json.dumps(x['datos'], ensure_ascii=False)}")
            print(f"  estado final: { {p: d['estado'] for p, d in f['estado_final']['pedidos'].items()} }")
        return 0
    resultado, filas = calibrar()
    print(f"{resultado['n']} intentos etiquetados · referencia: revisor A\n")
    print(f"{'contra A':<20} {'acuerdo':>8} {'kappa':>7} {'aprueba de más':>15} {'desaprueba de más':>18}")
    for nombre, r in resultado["comparaciones"].items():
        print(f"{nombre:<20} {r['acuerdo']:>8.0%} {r['kappa']:>7.2f} "
              f"{r['aprueba_lo_que_A_desaprueba']:>15} {r['desaprueba_lo_que_A_aprueba']:>18}")
    if a.mostrar:
        print()
        for f in filas:
            distintos = [n for n in ("humano_b", "juez_texto", "juez_con_evidencia") if f[n] != f["humano_a"]]
            if distintos:
                print(f"{f['version']} {f['caso']} #{f['intento']} · A: {f['humano_a']} · "
                      f"discrepan: {', '.join(distintos)} · {f['nota']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
