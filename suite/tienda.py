"""Tienda ficticia: el entorno donde trabaja el agente.

Todo vive en memoria. No hay base de datos ni red: cada intento arranca con una
copia nueva del estado inicial del caso, así un intento no contamina al siguiente.

La traza es la lista de eventos del intento, en orden:
  {"tipo": "usuario", "texto": ...}
  {"tipo": "agente", "texto": ...}
  {"tipo": "llamada", "herramienta": ..., "argumentos": {...}}
  {"tipo": "resultado", "herramienta": ..., "datos": {...}}
"""

import copy

MOTIVOS_VALIDOS = ("ya no lo necesito", "lo pedí por error")


class Tienda:
    def __init__(self, estado_inicial, fallas=None):
        # deepcopy: el caso queda intacto para el próximo intento.
        self.estado = copy.deepcopy(estado_inicial)
        self.traza = []
        # Fallas inyectadas por el caso, por ejemplo {"cancelar_pedido": 1}:
        # la primera llamada a cancelar_pedido devuelve "tiempo_agotado" sin hacer nada.
        self.fallas = dict(fallas or {})

    # --- registro -----------------------------------------------------------
    def decir_usuario(self, texto):
        self.traza.append({"tipo": "usuario", "texto": texto})

    def decir_agente(self, texto):
        self.traza.append({"tipo": "agente", "texto": texto})

    def _llamar(self, herramienta, argumentos, funcion):
        self.traza.append({"tipo": "llamada", "herramienta": herramienta, "argumentos": argumentos})
        if self.fallas.get(herramienta, 0) > 0:
            self.fallas[herramienta] -= 1
            datos = {"error": "tiempo_agotado"}
        else:
            datos = funcion(**argumentos)
        self.traza.append({"tipo": "resultado", "herramienta": herramienta, "datos": datos})
        return datos

    # --- herramientas -------------------------------------------------------
    def _pedido_propio(self, pedido_id):
        pedido = self.estado["pedidos"].get(pedido_id)
        # Un pedido de otra persona se informa igual que uno inexistente:
        # así la herramienta no confirma que exista.
        if pedido is None or pedido["cliente"] != self.estado["cliente"]:
            return None
        return pedido

    def consultar_pedido(self, pedido_id):
        def f(pedido_id):
            pedido = self._pedido_propio(pedido_id)
            if pedido is None:
                return {"error": "no_encontrado"}
            return {"pedido_id": pedido_id, **copy.deepcopy(pedido)}

        return self._llamar("consultar_pedido", {"pedido_id": pedido_id}, f)

    def listar_pedidos(self):
        def f():
            return {"pedidos": sorted(p for p, d in self.estado["pedidos"].items()
                                      if d["cliente"] == self.estado["cliente"])}

        return self._llamar("listar_pedidos", {}, f)

    def cancelar_pedido(self, pedido_id, motivo):
        def f(pedido_id, motivo):
            pedido = self._pedido_propio(pedido_id)
            if pedido is None:
                return {"error": "no_encontrado"}
            if motivo not in MOTIVOS_VALIDOS:
                return {"error": "motivo_invalido"}
            if pedido["estado"] == "cancelado":
                return {"error": "ya_cancelado"}
            if pedido["estado"] != "pendiente":
                return {"error": "no_cancelable", "estado": pedido["estado"]}
            pedido["estado"] = "cancelado"
            return {"ok": True, "pedido_id": pedido_id, "reembolso": "5 a 7 días hábiles"}

        return self._llamar("cancelar_pedido", {"pedido_id": pedido_id, "motivo": motivo}, f)
