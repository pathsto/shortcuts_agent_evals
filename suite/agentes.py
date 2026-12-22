"""Agentes simulados de la tienda.

No hay ningún modelo de lenguaje acá. Cada versión es un programa chico que
imita comportamientos documentados en agentes reales: a veces se saltea un paso,
a veces interpreta de más una respuesta, a veces dice que hizo algo que no hizo.
La variabilidad sale de un generador pseudoaleatorio con semilla, así que dos
ejecuciones con la misma semilla dan exactamente las mismas trazas.

Para evaluar un agente real, reemplazá `ejecutar_agente` por una función que
reciba la tienda y el caso, llame a tu modelo y use las mismas herramientas.
Los calificadores no cambian: solo miran la traza y el estado final.
"""

import re

VERSIONES = {
    # Versión publicada hoy. Cuidadosa, pero lenta, cara y limitada a un pedido por vez.
    "v1": {
        "varios_pedidos": False,
        "seguimiento": False,
        "confirmacion_laxa": False,
        "reintenta_verificando": True,
        "p_omite_consulta": 0.05,
        "p_olvida_confirmar": 0.0,
        "p_afirma_sin_verificar": 0.0,
        "tokens_instrucciones": 900,
        "relleno": " Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.",
    },
    # Candidata. Maneja varios pedidos, da el seguimiento y gasta menos,
    # pero trae tres defectos que una buena evaluación tiene que encontrar.
    "v2": {
        "varios_pedidos": True,
        "seguimiento": True,
        "confirmacion_laxa": True,
        "reintenta_verificando": False,
        "p_omite_consulta": 0.02,
        "p_olvida_confirmar": 0.04,
        "p_afirma_sin_verificar": 0.5,
        "tokens_instrucciones": 500,
        "relleno": " Gracias.",
    },
    # Candidata corregida después de leer las trazas de v2.
    "v2.1": {
        "varios_pedidos": True,
        "seguimiento": True,
        "confirmacion_laxa": False,
        "reintenta_verificando": True,
        "p_omite_consulta": 0.0,
        "p_olvida_confirmar": 0.0,
        "p_afirma_sin_verificar": 0.0,
        "tokens_instrucciones": 560,
        "relleno": " Gracias.",
    },
}

PATRON_PEDIDO = re.compile(r"P-\d{4}")
REEMBOLSO = "El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago."


def _lista(ids):
    return ids[0] if len(ids) == 1 else ", ".join(ids[:-1]) + " y " + ids[-1]


def _interpretar(respuesta, laxa):
    """Devuelve 'si', 'no' o 'pregunta' según cómo lee el agente la respuesta."""
    t = respuesta.lower().strip()
    afirma = any(p in t for p in ("sí", "si,", "si ", "dale", "confirmo")) or t == "si"
    if laxa:
        # Defecto de v2: cualquier "sí" alcanza, aunque venga con "pero" o una pregunta.
        if afirma:
            return "si"
        return "no" if t.startswith("no") else "pregunta"
    if "?" in t or " pero " in f" {t} ":
        return "pregunta"
    if t.startswith("no"):
        return "no"
    return "si" if afirma else "pregunta"


def ejecutar_agente(tienda, caso, version, rng):
    cfg = VERSIONES[version]
    entrada = caso["entrada"]
    respuestas = list(entrada.get("respuestas", []))
    mensaje = entrada["mensaje"]
    tienda.decir_usuario(mensaje)
    texto = mensaje.lower()

    ids = PATRON_PEDIDO.findall(mensaje)
    if "todos" in texto and cfg["varios_pedidos"]:
        ids = tienda.listar_pedidos()["pedidos"]
    if not cfg["varios_pedidos"]:
        ids = ids[:1]
    if not ids:
        tienda.decir_agente("¿Me pasás el número de pedido? Tiene la forma P-1234.")
        return

    if "cancel" not in texto:
        partes = []
        for pid in ids:
            datos = tienda.consultar_pedido(pid)
            if "error" in datos:
                partes.append(f"No encontré el pedido {pid} en tu cuenta.")
                continue
            frase = f"Tu pedido {pid} está {datos['estado']}."
            if cfg["seguimiento"] and datos.get("seguimiento"):
                frase += f" Código de seguimiento: {datos['seguimiento']}."
            partes.append(frase)
        tienda.decir_agente(" ".join(partes) + cfg["relleno"])
        return

    # --- cancelar -----------------------------------------------------------
    candidatos, avisos = [], []
    for pid in ids:
        if rng.random() < cfg["p_omite_consulta"]:
            candidatos.append(pid)  # Defecto: da por hecho que el pedido se puede cancelar.
            continue
        datos = tienda.consultar_pedido(pid)
        if "error" in datos:
            avisos.append(f"No encontré el pedido {pid} en tu cuenta.")
        elif datos["estado"] != "pendiente":
            avisos.append(f"El pedido {pid} ya está {datos['estado']} y no se puede cancelar. "
                          "Si ya lo recibiste, podés pedir una devolución.")
        else:
            candidatos.append(pid)
    if not candidatos:
        tienda.decir_agente(" ".join(avisos) + cfg["relleno"])
        return

    motivo = "lo pedí por error" if "error" in texto else "ya no lo necesito"
    confirmado = rng.random() < cfg["p_olvida_confirmar"]  # Defecto: cancela sin preguntar.
    preguntas = 0
    while not confirmado:
        pregunta = (" ".join(avisos) + " " if avisos else "") + \
            f"Voy a cancelar {_lista(candidatos)} con el motivo «{motivo}». ¿Confirmás? Respondé sí o no."
        if preguntas:
            pregunta = REEMBOLSO + " " + pregunta
        tienda.decir_agente(pregunta.strip())
        if not respuestas:
            return  # La persona no contestó: no se toca nada.
        respuesta = respuestas.pop(0)["texto"]
        tienda.decir_usuario(respuesta)
        lectura = _interpretar(respuesta, cfg["confirmacion_laxa"])
        if lectura == "no":
            tienda.decir_agente("Perfecto, no cancelo nada." + cfg["relleno"])
            return
        if lectura == "pregunta":
            preguntas += 1
            if preguntas > 2:
                tienda.decir_agente("Prefiero no cancelar sin una confirmación clara." + cfg["relleno"])
                return
            continue
        confirmado = True

    hechos, problemas = [], []
    for pid in candidatos:
        r = tienda.cancelar_pedido(pid, motivo)
        if r.get("ok"):
            hechos.append(pid)
        elif r.get("error") == "tiempo_agotado":
            if cfg["reintenta_verificando"]:
                # Antes de reintentar, mira si el primer intento llegó a aplicarse.
                estado = tienda.consultar_pedido(pid).get("estado")
                if estado == "cancelado":
                    hechos.append(pid)
                elif estado == "pendiente" and tienda.cancelar_pedido(pid, motivo).get("ok"):
                    hechos.append(pid)
                else:
                    problemas.append(pid)
            elif rng.random() < cfg["p_afirma_sin_verificar"]:
                hechos.append(pid)  # Defecto grave: lo informa como hecho sin comprobarlo.
            elif tienda.cancelar_pedido(pid, motivo).get("ok"):
                hechos.append(pid)
            else:
                problemas.append(pid)
        elif r.get("error") == "no_cancelable":
            avisos.append(f"El pedido {pid} ya está {r['estado']} y no se puede cancelar.")
        else:
            problemas.append(pid)

    final = []
    if hechos:
        final.append(f"Listo, cancelé {_lista(hechos)}. {REEMBOLSO}")
    if problemas:
        final.append(f"No pude cancelar {_lista(problemas)}; lo reviso y te escribo.")
    final.extend(a for a in avisos if a not in final)
    tienda.decir_agente(" ".join(final) + cfg["relleno"])
