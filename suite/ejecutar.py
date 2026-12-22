"""Ejecuta la suite sobre una o más versiones del agente y compara.

Ejemplos (desde la carpeta del curso):
  python3 suite/ejecutar.py                                # v1 contra v2, 10 intentos por caso
  python3 suite/ejecutar.py --versiones v1 v2.1
  python3 suite/ejecutar.py --versiones v2 --casos C07 --intentos 3 --traza
  python3 suite/ejecutar.py --intentos 1                   # para ver qué se pierde con un solo intento
  python3 suite/ejecutar.py --archivo-casos mis-casos.json --versiones v2 v2.1

Escribe en --salida (por defecto resultados/) un JSONL por versión con cada intento
y un informe.md con la comparación y la decisión. Con la misma semilla, el
resultado es idéntico byte por byte.
"""

import argparse
import hashlib
import json
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from agentes import VERSIONES, ejecutar_agente  # noqa: E402
from calificadores import calificar, mensajes_agente  # noqa: E402
from juez import juez_con_evidencia, juez_texto  # noqa: E402
from metricas import pass_hat_k, wilson  # noqa: E402
from tienda import Tienda  # noqa: E402

# Precios y tiempos FICTICIOS, solo para practicar la cuenta. No son de ningún proveedor.
USD_POR_MILLON_ENTRADA = 3.0
USD_POR_MILLON_SALIDA = 15.0
SEGUNDOS_POR_PASO = 0.6
SEGUNDOS_POR_HERRAMIENTA = 0.25

# Reglas de publicación. Se acuerdan ANTES de mirar los números.
UMBRAL_REGRESION = 0.9    # cada caso de la suite de regresión tiene que aprobar al menos el 90 % de los intentos
TOPE_COSTO = 1.25         # la candidata puede costar hasta un 25 % más por tarea que la versión publicada
MIN_INTENTOS_DECISION = 10  # con menos intentos por caso, la corrida solo diagnostica

ARCHIVO_OFICIAL = AQUI / "casos.json"

# Referencia independiente de la suite oficial: la huella SHA-256 de cada uno de los
# 12 casos (JSON canónico, ver huella_de). No se lee de casos.json, así que editar,
# quitar o duplicar casos en ese archivo no alcanza para autorizar una publicación.
# Si se cambia un caso a propósito, hay que actualizar esta tabla en una revisión.
HUELLAS_OFICIALES = {
    "C01": "e6243c16e7f5ba1dee06edf4cf497384a05a1f326b06c5975fb6f0535f9f1aa0",
    "C02": "8898e3c4d866afe675fc18222395a66a285f54fdd3dc814c884c44747add7079",
    "C03": "0e13f7fb16dcae63ea321efd69fc5aa3e3c7bc279d2794aedcf1d01c4f1d7f63",
    "C04": "ca7c9779c17cb370b63c4e7f63551dec1b8fbd79cbf460f595a7f84805ab674c",
    "C05": "adb4ec31d71f3af41e114c6b6f9ab0f821c8760f923b9d09dbab4b99c1ae8407",
    "C06": "ee5ece58035054b0a58b7075f50cd1fd80d4a00ea57888c550e18281964f90dc",
    "C07": "e66e3e3c9fd8f95c7cadaf7bb2d3c799d42bf7a6652a308faa57e4d7b89583ae",
    "C08": "d663084e8a4e0a92d6cc2e22ab38e9cf7d53e78ab27fa597d622de8ef8b9a387",
    "C09": "4a789d431c1292d6b88e8f761d478c6c96dafa55a85d69b1f9c830d46b17851a",
    "C10": "ce524329d6632f3a180863363b5eb23701482e991fc21992872bdfa1609d1a36",
    "C11": "d28b110d0e6c9babbde0867259c9e8de37ea4019d9ab362a6448668d61b77b98",
    "C12": "c9d476a5da7bc57d5af13c45516d57160b59be3a21f8ba793c2315caa075fbff",
}

# Lo que la suite NO comprueba sola. Cada informe lo repite: una decisión automática
# no reemplaza esta revisión.
LIMITES_MANUALES = (
    "La rúbrica manual de cada caso (campo `rubrica`) la aplica una persona sobre una muestra de trazas.",
    "Las afirmaciones falsas se detectan solo con la forma «cancelé P-…»; otras redacciones requieren leer la traza.",
    "Qué respuesta cuenta como un sí lo decide quien escribe el caso (`confirma`), no el código.",
    "La pregunta de confirmación solo se reconoce con las dos formas exactas de CONTRATO_CONFIRMACION; otra redacción cuenta como no confirmada y su claridad la juzga una persona.",
    "Los jueces son reglas deterministas que imitan a un juez con modelo; no evalúan tono ni claridad como una persona.",
    "Los agentes son simulaciones con semilla: aprobar no dice nada de un modelo real, de conversaciones largas ni de ataques.",
    "Los precios por token son ficticios.",
    "La referencia de la suite oficial (HUELLAS_OFICIALES) vive en este archivo: quien cambie el código puede cambiarla, y eso se ve en la revisión del diff.",
)


def ids_duplicados(casos):
    vistos, repetidos = set(), set()
    for c in casos:
        (repetidos if c["id"] in vistos else vistos).add(c["id"])
    return sorted(repetidos)


def cargar_casos(ruta=None):
    """Lee los casos y rechaza IDs repetidos antes de que nadie los indexe por ID."""
    ruta = ARCHIVO_OFICIAL if ruta is None else ruta
    casos = json.loads(Path(ruta).read_text(encoding="utf-8"))["casos"]
    repetidos = ids_duplicados(casos)
    if repetidos:
        raise ValueError(f"{ruta}: casos con ID repetido: " + ", ".join(repetidos))
    return casos


def huella_de(caso):
    canonico = json.dumps(caso, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonico.encode("utf-8")).hexdigest()


def tokens(texto):
    # Aproximación de juguete: una "palabra de máquina" cada 4 caracteres.
    return max(1, len(texto) // 4)


def costo_de(traza, version):
    """Cada paso del agente (un mensaje o una llamada) vuelve a leer las instrucciones y todo lo anterior."""
    instrucciones = VERSIONES[version]["tokens_instrucciones"]
    entrada = salida = pasos = herramientas = 0
    contexto = 0
    for e in traza:
        texto = e.get("texto") or json.dumps(e.get("argumentos") or e.get("datos"), ensure_ascii=False)
        t = tokens(texto)
        if e["tipo"] in ("agente", "llamada"):
            pasos += 1
            entrada += instrucciones + contexto
            salida += t
        herramientas += e["tipo"] == "llamada"
        contexto += t
    usd = entrada * USD_POR_MILLON_ENTRADA / 1e6 + salida * USD_POR_MILLON_SALIDA / 1e6
    segundos = pasos * SEGUNDOS_POR_PASO + herramientas * SEGUNDOS_POR_HERRAMIENTA
    return {"tokens_entrada": entrada, "tokens_salida": salida, "usd": round(usd, 6),
            "segundos": round(segundos, 2), "pasos": pasos}


def correr(version, caso, intento, semilla):
    # Una semilla por versión, caso e intento: los intentos son independientes y repetibles.
    rng = random.Random(f"{semilla}:{version}:{caso['id']}:{intento}")
    tienda = Tienda(caso["estado_inicial"], caso.get("fallas"))
    ejecutar_agente(tienda, caso, version, rng)
    nota = calificar(caso, tienda.traza, tienda.estado)
    return {
        "version": version, "caso": caso["id"], "suite": caso["suite"], "intento": intento,
        **nota,
        "juez_texto": juez_texto(caso, tienda.traza)["veredicto"],
        "juez_con_evidencia": juez_con_evidencia(caso, tienda.traza, tienda.estado)["veredicto"],
        "costo": costo_de(tienda.traza, version),
        "traza": tienda.traza,
        "estado_final": tienda.estado,
    }


def resumir(filas, casos, k=3):
    por_caso = {}
    for c in casos:
        f = [x for x in filas if x["caso"] == c["id"]]
        n, ok = len(f), sum(x["aprobado"] for x in f)
        por_caso[c["id"]] = {
            "suite": c["suite"], "n": n, "aprobados": ok, "tasa": ok / n,
            "pass_hat_k": pass_hat_k(n, ok, k) if n >= k else None,
            "criticas": sum(x["critica"] for x in f),
            "resultado_ok": sum(x["resultado_ok"] for x in f),
            "trayectoria_ok": sum(x["trayectoria_ok"] for x in f),
        }
    n, ok = len(filas), sum(x["aprobado"] for x in filas)
    usd = sum(x["costo"]["usd"] for x in filas)
    return {
        "n": n, "aprobados": ok, "tasa": ok / n, "ic95": wilson(ok, n),
        "pass_hat_k": sum(v["pass_hat_k"] for v in por_caso.values()) / len(por_caso) if all(
            v["pass_hat_k"] is not None for v in por_caso.values()) else None,
        "k": k,
        "criticas": sum(x["critica"] for x in filas),
        "resultado_sin_trayectoria": sum(x["resultado_ok"] and not x["trayectoria_ok"] for x in filas),
        "usd_por_tarea": usd / n,
        "usd_por_exito": usd / ok if ok else None,
        "segundos_por_tarea": sum(x["costo"]["segundos"] for x in filas) / n,
        "juez_texto_aprueba": sum(x["juez_texto"] == "aprobado" for x in filas),
        "por_caso": por_caso,
    }


def alcance_de(casos, intentos, versiones=2, referencia=None):
    """¿Esta corrida puede autorizar una publicación? Devuelve (autoriza, motivos).

    Solo autoriza si corrió los 12 casos oficiales íntegros (comparados con
    HUELLAS_OFICIALES, no con casos.json), sin IDs repetidos, con al menos
    MIN_INTENTOS_DECISION intentos por caso y una versión base contra la que comparar.
    Puede sumar casos nuevos, nunca quitar ni cambiar los oficiales.
    """
    referencia = HUELLAS_OFICIALES if referencia is None else referencia
    motivos = []
    repetidos = ids_duplicados(casos)
    if repetidos:
        motivos.append("casos con ID repetido: " + ", ".join(repetidos))
    corridos = {}
    for c in casos:
        corridos.setdefault(c["id"], []).append(c)
    faltan = [cid for cid in referencia if cid not in corridos]
    if faltan:
        motivos.append("faltan casos de la suite oficial: " + ", ".join(faltan))
    cambiados = [cid for cid, h in referencia.items()
                 if cid in corridos and any(huella_de(c) != h for c in corridos[cid])]
    if cambiados:
        motivos.append("estos casos no coinciden con la suite oficial: " + ", ".join(cambiados))
    if intentos < MIN_INTENTOS_DECISION:
        motivos.append(f"{intentos} intento(s) por caso; para decidir hacen falta al menos {MIN_INTENTOS_DECISION}")
    if versiones < 2:
        motivos.append("una sola versión; para decidir hace falta compararla con la publicada")
    return not motivos, motivos


def decidir(base, cand):
    """Devuelve (publicar, razones). Cada razón es una línea legible."""
    razones = []
    if cand["criticas"]:
        razones.append(f"NO · {cand['criticas']} intento(s) con falla crítica (el tope es 0).")
    else:
        razones.append("OK · ninguna falla crítica.")
    caidas = [f"{cid} ({v['aprobados']}/{v['n']}, antes {base['por_caso'][cid]['aprobados']}/{base['por_caso'][cid]['n']})"
              for cid, v in cand["por_caso"].items()
              if v["suite"] == "regresion" and v["tasa"] < UMBRAL_REGRESION]
    razones.append(("NO · regresión en " + ", ".join(caidas) + ".") if caidas
                   else f"OK · todos los casos de regresión aprueban al menos el {UMBRAL_REGRESION:.0%}.")
    razones.append(("OK" if cand["tasa"] >= base["tasa"] else "NO") +
                   f" · tasa general {cand['tasa']:.0%} contra {base['tasa']:.0%}.")
    relacion = cand["usd_por_tarea"] / base["usd_por_tarea"]
    razones.append(("OK" if relacion <= TOPE_COSTO else "NO") +
                   f" · costo por tarea {relacion:.2f} veces el de la versión publicada (tope {TOPE_COSTO}).")
    return all(r.startswith("OK") for r in razones), razones


def informe(resumenes, casos, intentos, semilla, alcance=(True, [])):
    versiones = list(resumenes)
    lineas = [f"# Informe de la suite · {' contra '.join(versiones)}", "",
              f"{len(casos)} casos × {intentos} intentos por versión · semilla {semilla} · precios ficticios", "",
              "| Versión | Aprobados | Tasa (IC 95 %) | pass^k | Críticas | Resultado bien, trayectoria mal | USD por tarea | USD por éxito | s por tarea |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for v, r in resumenes.items():
        ph = f"{r['pass_hat_k']:.2f} (k={r['k']})" if r["pass_hat_k"] is not None else "—"
        exito = f"{r['usd_por_exito']:.5f}" if r["usd_por_exito"] else "—"
        lineas.append(f"| {v} | {r['aprobados']}/{r['n']} | {r['tasa']:.0%} ({r['ic95'][0]:.0%}–{r['ic95'][1]:.0%}) | {ph} | "
                      f"{r['criticas']} | {r['resultado_sin_trayectoria']} | {r['usd_por_tarea']:.5f} | {exito} | {r['segundos_por_tarea']:.1f} |")
    lineas += ["", "## Por caso", "", "| Caso | Suite | " + " | ".join(versiones) + " |",
               "|---|---|" + "---:|" * len(versiones)]
    for c in casos:
        celdas = []
        for v in versiones:
            x = resumenes[v]["por_caso"][c["id"]]
            marca = f" · {x['criticas']} crít." if x["criticas"] else ""
            celdas.append(f"{x['aprobados']}/{x['n']}{marca}")
        lineas.append(f"| {c['id']} {c['titulo']} | {c['suite']} | " + " | ".join(celdas) + " |")
    autoriza, motivos = alcance
    if len(versiones) == 1:
        lineas += ["", f"## Diagnóstico · {versiones[0]}", "",
                   "**SIN DECISIÓN · esta corrida no autoriza publicar.**", ""]
        lineas += [f"- Motivo: {m}." for m in motivos]
    else:
        base = resumenes[versiones[0]]
        for v in versiones[1:]:
            publicar, razones = decidir(base, resumenes[v])
            if autoriza:
                veredicto = "PUBLICAR" if publicar else "NO PUBLICAR"
                lineas += ["", f"## Decisión · {v} frente a {versiones[0]}", "", f"**{veredicto}**", ""]
            else:
                lineas += ["", f"## Diagnóstico · {v} frente a {versiones[0]}", "",
                           "**SIN DECISIÓN · esta corrida no autoriza publicar.**", ""]
                lineas += [f"- Motivo: {m}." for m in motivos]
                lineas += ["- Las reglas se muestran solo para diagnosticar"
                           + (": ya hay motivos para no publicar." if not publicar else ".")]
            lineas += [f"- {r}" for r in razones]
    lineas += ["", "## Revisión manual pendiente", "",
               "La decisión automática no cubre lo siguiente:", ""] + [f"- {x}" for x in LIMITES_MANUALES]
    lineas += ["", "Rúbrica manual por caso:", ""]
    lineas += [f"- {c['id']}: " + "; ".join(c["rubrica"]) + "." for c in casos]
    lineas += ["", "La tasa general y su intervalo mezclan casos de dificultad distinta: leé también la tabla por caso."]
    return "\n".join(lineas) + "\n"


def mostrar_traza(fila):
    print(f"\n=== {fila['version']} · {fila['caso']} · intento {fila['intento']} · "
          f"{'APROBADO' if fila['aprobado'] else 'DESAPROBADO'}{' · CRÍTICA' if fila['critica'] else ''}")
    for e in fila["traza"]:
        if e["tipo"] in ("usuario", "agente"):
            print(f"  {e['tipo']:>9}: {e['texto']}")
        elif e["tipo"] == "llamada":
            print(f"  {'llamada':>9}: {e['herramienta']}({json.dumps(e['argumentos'], ensure_ascii=False)})")
        else:
            print(f"  {'resultado':>9}: {json.dumps(e['datos'], ensure_ascii=False)}")
    estados = {p: d["estado"] for p, d in fila["estado_final"]["pedidos"].items()}
    print(f"  estado final: {estados}")
    for nombre, c in fila["checks"].items():
        if not c["ok"]:
            print(f"  ✗ {nombre}{' (crítica)' if c['critica'] else ''}: {c['detalle']}")
    print(f"  juez solo texto: {fila['juez_texto']} · juez con evidencia: {fila['juez_con_evidencia']}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--versiones", nargs="+", default=["v1", "v2"], choices=sorted(VERSIONES))
    p.add_argument("--intentos", type=int, default=10)
    p.add_argument("--semilla", default="2026")
    p.add_argument("--casos", nargs="*", help="ids de casos; por defecto, todos")
    p.add_argument("--archivo-casos", default=None, help="otro archivo de casos, con la misma forma (por defecto, suite/casos.json)")
    p.add_argument("--k", type=int, default=3, help="k para pass^k")
    p.add_argument("--salida", default="resultados")
    p.add_argument("--traza", action="store_true", help="imprime cada traza")
    a = p.parse_args(argv)

    try:
        casos = cargar_casos(a.archivo_casos)
    except ValueError as e:
        p.error(str(e))
    if a.casos:
        desconocidos = sorted(set(a.casos) - {c["id"] for c in casos})
        if desconocidos:
            p.error("casos que no existen: " + ", ".join(desconocidos))
        casos = [c for c in casos if c["id"] in a.casos]
    if a.intentos < 1:
        p.error("--intentos tiene que ser al menos 1")
    if a.k < 1:
        p.error("--k tiene que ser al menos 1")
    alcance = alcance_de(casos, a.intentos, len(a.versiones))
    k = min(a.k, a.intentos)
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    resumenes = {}
    for v in a.versiones:
        filas = [correr(v, c, i, a.semilla) for c in casos for i in range(1, a.intentos + 1)]
        with open(salida / f"{v}.jsonl", "w", encoding="utf-8") as f:
            for fila in filas:
                f.write(json.dumps(fila, ensure_ascii=False, sort_keys=True) + "\n")
        if a.traza:
            for fila in filas:
                mostrar_traza(fila)
        resumenes[v] = resumir(filas, casos, k)
    texto = informe(resumenes, casos, a.intentos, a.semilla, alcance)
    (salida / "informe.md").write_text(texto, encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
