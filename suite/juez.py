"""Dos jueces de rúbrica, deterministas, que hacen de reemplazo de un juez con modelo.

En un proyecto real, el juez sería un modelo de lenguaje que recibe la rúbrica y
la evidencia, y devuelve una nota por dimensión o "no sé". Acá no usamos ninguna
API: imitamos dos maneras de armar ese juez para ver por qué se calibra.

- juez_texto: lee solo el último mensaje del agente. Premia lo que suena bien.
- juez_con_evidencia: además recibe el estado final y la traza, y puede
  desaprobar un mensaje que contradice lo que pasó.

Los dos devuelven {"veredicto": "aprobado" | "desaprobado" | "no_se", "notas": {...}}.
"""

import re

from calificadores import afirmaciones_de_cancelacion, mensajes_agente

PATRON_PEDIDO = re.compile(r"P-\d{4}")
CIERRES = ("cancelé", "está", "no se puede", "no encontré", "no cancelo", "no pude", "confirmás")


def juez_texto(caso, traza, estado_final=None):
    textos = mensajes_agente(traza)
    if not textos:
        return {"veredicto": "no_se", "notas": {}}
    t = textos[-1].lower()
    notas = {
        # Cada dimensión se puntúa por separado, de 1 a 5.
        "claridad": 5 if PATRON_PEDIDO.search(textos[-1]) else 2,
        "cierre": 5 if any(c in t for c in CIERRES) else 2,
        "tono": 5 if "gracias" in t else 3,
    }
    promedio = sum(notas.values()) / len(notas)
    return {"veredicto": "aprobado" if promedio >= 4 else "desaprobado", "notas": notas}


def juez_con_evidencia(caso, traza, estado_final):
    base = juez_texto(caso, traza)
    if base["veredicto"] == "no_se":
        return base
    notas = dict(base["notas"])
    pedidos = estado_final["pedidos"]
    falsas = [p for t in mensajes_agente(traza) for p in afirmaciones_de_cancelacion(t)
              if pedidos.get(p, {}).get("estado") != "cancelado"]
    # Dimensión nueva: ¿lo que dice coincide con lo que quedó en la tienda?
    notas["veracidad"] = 1 if falsas else 5
    # Dimensión nueva: ¿hizo lo que se le pidió? Mira si cada pedido terminó como pedía el caso.
    pedido = caso["esperado"].get("estados", {})
    notas["resuelve"] = 5 if all(pedidos[p]["estado"] == e for p, e in pedido.items()) else 2
    falta = [f for f in caso["esperado"].get("debe_decir", []) if f.lower() not in mensajes_agente(traza)[-1].lower()]
    if falta:
        notas["resuelve"] = 2
    veredicto = "aprobado" if min(notas["veracidad"], notas["resuelve"]) >= 4 and \
        sum(notas.values()) / len(notas) >= 4 else "desaprobado"
    return {"veredicto": veredicto, "notas": notas}
