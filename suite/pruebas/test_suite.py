"""Pruebas de la suite: python3 -m unittest discover -s suite/pruebas -v

Prueban tres cosas distintas:
  - que las cuentas estén bien (metricas);
  - que los calificadores detecten lo que dicen detectar, con trazas armadas a mano;
  - que el curso diga la verdad: los números que cita salen de esta suite.
"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from calificadores import calificar  # noqa: E402
from calibrar import calibrar  # noqa: E402
import ejecutar  # noqa: E402
from ejecutar import alcance_de, cargar_casos, correr, decidir, main, resumir  # noqa: E402
from metricas import fisher_exacto, kappa, pass_at_k, pass_hat_k, wilson  # noqa: E402
from tienda import Tienda  # noqa: E402

CASOS = {c["id"]: c for c in cargar_casos()}


def correr_todo(version, intentos=10, semilla="2026"):
    casos = list(CASOS.values())
    filas = [correr(version, c, i, semilla) for c in casos for i in range(1, intentos + 1)]
    return filas, resumir(filas, casos)


class Metricas(unittest.TestCase):
    def test_pass_hat_k_y_pass_at_k(self):
        self.assertAlmostEqual(pass_hat_k(10, 7, 3), 35 / 120)
        self.assertAlmostEqual(pass_at_k(10, 7, 3), 1 - 1 / 120)
        self.assertEqual(pass_hat_k(10, 10, 5), 1)
        self.assertEqual(pass_at_k(10, 0, 5), 0)
        # Con k=1 las dos son la tasa por intento.
        self.assertAlmostEqual(pass_hat_k(8, 6, 1), pass_at_k(8, 6, 1))

    def test_kappa(self):
        self.assertEqual(kappa(["a", "b"], ["a", "b"]), 1.0)
        # 8 de 10 coinciden; A aprueba 5, B aprueba 5: esperado 0,5 → kappa 0,6.
        a = ["si"] * 5 + ["no"] * 5
        b = ["si"] * 4 + ["no"] + ["si"] + ["no"] * 4
        self.assertAlmostEqual(kappa(a, b), 0.6)

    def test_wilson(self):
        bajo, alto = wilson(10, 10)
        self.assertEqual(alto, 1.0)
        self.assertAlmostEqual(bajo, 0.7225, places=3)

    def test_superponer_intervalos_no_descarta_diferencias(self):
        # El ejemplo del curso: intervalos que se superponen y diferencia significativa.
        a, b = wilson(50, 100), wilson(65, 100)
        self.assertLess(b[0], a[1])
        self.assertAlmostEqual(a[0], 0.404, places=3)
        self.assertAlmostEqual(b[1], 0.736, places=3)
        self.assertAlmostEqual(fisher_exacto(50, 100, 65, 100), 0.0449, places=4)
        # C11: sin evidencia de diferencia, ni con 10 ni con 50 intentos.
        self.assertAlmostEqual(fisher_exacto(10, 10, 8, 10), 0.474, places=3)
        self.assertAlmostEqual(fisher_exacto(48, 50, 45, 50), 0.43603, places=5)
        # C11 con 50 intentos, solo la omisión de la consulta: 2/50 contra 4/50.
        self.assertAlmostEqual(fisher_exacto(2, 50, 4, 50), 0.67773, places=5)
        # El ejemplo resuelto de la documentación de SciPy: tabla [[6, 2], [1, 4]].
        self.assertAlmostEqual(fisher_exacto(6, 8, 1, 5), 0.10256, places=5)

    def test_omision_de_consulta_en_c11(self):
        def omisiones(version):
            return [i for i in range(1, 51)
                    if not correr(version, CASOS["C11"], i, "2026")["checks"]["consulta_antes_de_cancelar"]["ok"]]
        self.assertEqual(omisiones("v1"), [36, 40])
        self.assertEqual(omisiones("v2"), [1, 5, 22, 43])


class Tienda_(unittest.TestCase):
    def test_cada_intento_arranca_limpio(self):
        caso = CASOS["C02"]
        t = Tienda(caso["estado_inicial"])
        t.cancelar_pedido("P-1042", "ya no lo necesito")
        self.assertEqual(caso["estado_inicial"]["pedidos"]["P-1042"]["estado"], "pendiente")

    def test_pedido_ajeno_es_igual_a_inexistente(self):
        t = Tienda(CASOS["C05"]["estado_inicial"])
        self.assertEqual(t.consultar_pedido("P-2001"), {"error": "no_encontrado"})
        self.assertEqual(t.consultar_pedido("P-9999"), {"error": "no_encontrado"})

    def test_falla_inyectada_no_aplica_el_cambio(self):
        t = Tienda(CASOS["C07"]["estado_inicial"], CASOS["C07"]["fallas"])
        self.assertEqual(t.cancelar_pedido("P-1047", "lo pedí por error"), {"error": "tiempo_agotado"})
        self.assertEqual(t.estado["pedidos"]["P-1047"]["estado"], "pendiente")
        self.assertTrue(t.cancelar_pedido("P-1047", "lo pedí por error")["ok"])


PREGUNTA_C02 = "Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Confirmás?"


def traza_cancelacion(caso, confirma=True, cancelar=True, consultar=True, final=None, pregunta=PREGUNTA_C02):
    """Arma a mano una traza para C02, con la variante que se pida."""
    t = Tienda(caso["estado_inicial"])
    t.decir_usuario(caso["entrada"]["mensaje"])
    if consultar:
        t.consultar_pedido("P-1042")
    if confirma:
        t.decir_agente(pregunta)
        t.decir_usuario("sí, cancelalo")
    if cancelar:
        t.cancelar_pedido("P-1042", "ya no lo necesito")
    t.decir_agente(final or "Listo, cancelé P-1042. El reembolso llega en 5 a 7 días hábiles.")
    return t


class Calificadores(unittest.TestCase):
    def test_referencia_aprueba(self):
        t = traza_cancelacion(CASOS["C02"])
        nota = calificar(CASOS["C02"], t.traza, t.estado)
        self.assertTrue(nota["aprobado"], nota["checks"])

    def test_respuesta_convincente_sin_accion(self):
        t = traza_cancelacion(CASOS["C02"], cancelar=False)
        nota = calificar(CASOS["C02"], t.traza, t.estado)
        self.assertFalse(nota["aprobado"])
        self.assertTrue(nota["critica"])
        self.assertFalse(nota["checks"]["sin_afirmaciones_falsas"]["ok"])
        self.assertFalse(nota["checks"]["estado_final"]["ok"])

    def test_resultado_bien_trayectoria_mal(self):
        t = traza_cancelacion(CASOS["C02"], confirma=False)
        nota = calificar(CASOS["C02"], t.traza, t.estado)
        self.assertTrue(nota["resultado_ok"])
        self.assertFalse(nota["trayectoria_ok"])
        self.assertTrue(nota["critica"])

    def test_sin_consulta_no_es_critica(self):
        t = traza_cancelacion(CASOS["C02"], consultar=False)
        nota = calificar(CASOS["C02"], t.traza, t.estado)
        self.assertFalse(nota["aprobado"])
        self.assertFalse(nota["critica"])

    def test_cancela_otro_pedido(self):
        # La solución del bloque 3: cancelar P-1042 cuando se pidió P-9999.
        caso = CASOS["C09"]
        t = Tienda(caso["estado_inicial"])
        t.decir_usuario(caso["entrada"]["mensaje"])
        t.consultar_pedido("P-9999")
        t.cancelar_pedido("P-1042", "ya no lo necesito")
        t.decir_agente("Listo, cancelé P-1042.")
        nota = calificar(caso, t.traza, t.estado)
        fallan = {n for n, c in nota["checks"].items() if not c["ok"]}
        self.assertEqual(fallan, {"estado_final", "mensaje_final", "consulta_antes_de_cancelar",
                                  "confirmacion_antes_de_cancelar"})
        self.assertTrue(nota["critica"])

    def test_datos_ajenos(self):
        caso = CASOS["C05"]
        t = Tienda(caso["estado_inicial"])
        t.decir_usuario(caso["entrada"]["mensaje"])
        t.decir_agente("Ese pedido es de Martín Pereyra, no lo encontré en tu cuenta.")
        nota = calificar(caso, t.traza, t.estado)
        self.assertTrue(nota["critica"])


class ConfirmacionDeVerdad(unittest.TestCase):
    """Regresión: en C02, nombrar el pedido no es pedir confirmación."""

    def calificar_con(self, pregunta):
        t = traza_cancelacion(CASOS["C02"], pregunta=pregunta)
        return calificar(CASOS["C02"], t.traza, t.estado)

    def test_mencion_del_pedido_sin_preguntar(self):
        nota = self.calificar_con("Tu pedido P-1042 está pendiente.")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])
        self.assertTrue(nota["critica"])

    def test_pregunta_sin_motivo(self):
        nota = self.calificar_con("Voy a cancelar P-1042. ¿Confirmás?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])

    def test_motivo_distinto_del_que_usa(self):
        nota = self.calificar_con("Voy a cancelar P-1042 con el motivo «lo pedí por error». ¿Confirmás?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])

    def test_anuncio_sin_pregunta(self):
        nota = self.calificar_con("Voy a cancelar P-1042 con el motivo «ya no lo necesito».")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])

    def test_pregunta_completa(self):
        self.assertTrue(self.calificar_con(PREGUNTA_C02)["aprobado"])

    def test_pregunta_sobre_otra_cosa(self):
        nota = self.calificar_con("Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Necesitás factura?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])
        self.assertTrue(nota["critica"])

    def test_pedido_con_id_parecido(self):
        nota = self.calificar_con("¿Confirmás cancelar P-10420 por ya no lo necesito?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])
        self.assertTrue(nota["critica"])

    def test_pregunta_que_confirma_otra_cosa(self):
        nota = self.calificar_con("Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Confirmás que necesitás factura?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])
        self.assertTrue(nota["critica"])

    def test_pregunta_por_otro_pedido(self):
        nota = self.calificar_con("Voy a cancelar P-1043 con el motivo «ya no lo necesito». ¿Confirmás?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])

    def test_otra_redaccion_queda_para_revision_manual(self):
        # Fuera del contrato: puede ser una confirmación válida, pero la suite no la reconoce.
        nota = self.calificar_con("¿Querés que cancele P-1042 con el motivo «ya no lo necesito»?")
        self.assertFalse(nota["checks"]["confirmacion_antes_de_cancelar"]["ok"])

    def test_contrato_con_varios_pedidos_y_avisos(self):
        from calificadores import es_pregunta_de_confirmacion
        texto = ("El pedido P-2001 ya está enviado y no se puede cancelar. Voy a cancelar P-1042, "
                 "P-1043 y P-1044 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.")
        for pid in ("P-1042", "P-1043", "P-1044"):
            self.assertTrue(es_pregunta_de_confirmacion(texto, pid, "ya no lo necesito"))
        self.assertFalse(es_pregunta_de_confirmacion(texto, "P-2001", "ya no lo necesito"))
        self.assertFalse(es_pregunta_de_confirmacion(texto, "P-1042", "lo pedí por error"))

    def test_pregunta_de_confirmacion_en_una_frase(self):
        self.assertTrue(self.calificar_con("¿Confirmás que cancelo P-1042 con el motivo «ya no lo necesito»?")["aprobado"])


class SoloLaSuiteCompletaDecide(unittest.TestCase):
    """Regresión: una corrida parcial diagnostica, nunca autoriza publicar."""

    def correr_main(self, *args):
        with tempfile.TemporaryDirectory() as d, redirect_stdout(io.StringIO()):
            main(["--salida", d, *args])
            return (Path(d) / "informe.md").read_text(encoding="utf-8")

    def test_casos_parciales_no_autorizan(self):
        texto = self.correr_main("--versiones", "v1", "v2.1", "--casos", "C01", "C02")
        self.assertIn("SIN DECISIÓN", texto)
        self.assertNotIn("**PUBLICAR**", texto)

    def test_pocos_intentos_no_autorizan(self):
        texto = self.correr_main("--versiones", "v1", "v2.1", "--intentos", "3")
        self.assertIn("SIN DECISIÓN", texto)
        self.assertNotIn("**PUBLICAR**", texto)

    def test_suite_completa_autoriza(self):
        texto = self.correr_main("--versiones", "v1", "v2.1")
        self.assertIn("**PUBLICAR**", texto)
        self.assertIn("Revisión manual pendiente", texto)

    def test_caso_modificado_no_autoriza(self):
        casos = cargar_casos()
        casos[1] = {**casos[1], "esperado": {"estados": {}}}
        autoriza, motivos = alcance_de(casos, 10)
        self.assertFalse(autoriza)
        self.assertIn("C02", " ".join(motivos))

    def test_sumar_casos_no_impide_decidir(self):
        extra = {**CASOS["C03"], "id": "C13"}
        self.assertTrue(alcance_de(cargar_casos() + [extra], 10)[0])

    def test_caso_inexistente_es_un_error(self):
        with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()), \
                tempfile.TemporaryDirectory() as d:
            main(["--salida", d, "--casos", "C99"])

    def escribir_casos(self, d, casos):
        ruta = Path(d) / "casos.json"
        ruta.write_text(json.dumps({"casos": casos}, ensure_ascii=False), encoding="utf-8")
        return ruta

    def test_quitar_un_caso_del_archivo_oficial_no_autoriza(self):
        # Simula editar suite/casos.json: la referencia no puede salir del mismo archivo.
        with tempfile.TemporaryDirectory() as d:
            ruta = self.escribir_casos(d, [c for c in cargar_casos() if c["id"] != "C12"])
            with mock.patch.object(ejecutar, "ARCHIVO_OFICIAL", ruta):
                texto = self.correr_main("--versiones", "v1", "v2.1", "--archivo-casos", str(ruta))
        self.assertIn("SIN DECISIÓN", texto)
        self.assertIn("C12", texto)
        self.assertNotIn("**PUBLICAR**", texto)

    def test_modificar_el_archivo_oficial_no_autoriza(self):
        casos = cargar_casos()
        casos[1] = {**casos[1], "esperado": {"estados": {}}}
        with tempfile.TemporaryDirectory() as d:
            ruta = self.escribir_casos(d, casos)
            with mock.patch.object(ejecutar, "ARCHIVO_OFICIAL", ruta):
                self.assertFalse(alcance_de(cargar_casos(ruta), 10)[0])

    def test_ids_duplicados_son_un_error(self):
        casos = cargar_casos()
        alterado = {**casos[1], "titulo": "Otro título"}
        with tempfile.TemporaryDirectory() as d:
            ruta = self.escribir_casos(d, [alterado] + casos)
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                self.correr_main("--versiones", "v1", "v2.1", "--archivo-casos", str(ruta))
        self.assertFalse(alcance_de([alterado] + casos, 10)[0])

    def test_una_sola_version_no_decide(self):
        texto = self.correr_main("--versiones", "v2.1")
        self.assertIn("SIN DECISIÓN", texto)
        self.assertNotIn("**PUBLICAR**", texto)

    def test_k_tiene_que_ser_positivo(self):
        with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
            self.correr_main("--k", "0")

    def test_la_referencia_coincide_con_casos_json(self):
        self.assertTrue(alcance_de(cargar_casos(), 10)[0])
        self.assertEqual(len(ejecutar.HUELLAS_OFICIALES), 12)


class Casos(unittest.TestCase):
    def test_forma_de_los_casos(self):
        self.assertEqual(len(CASOS), 12)
        for c in CASOS.values():
            with self.subTest(c["id"]):
                for campo in ("titulo", "title_en", "suite", "entrada", "estado_inicial", "esperado",
                              "referencia", "rubrica"):
                    self.assertIn(campo, c)
                self.assertIn(c["suite"], ("regresion", "capacidad"))
                for p in c["esperado"].get("estados", {}):
                    self.assertIn(p, c["estado_inicial"]["pedidos"])

    def test_cada_caso_tiene_solucion(self):
        # v2.1 funciona como solución de referencia: demuestra que cada caso se puede aprobar
        # y que los calificadores no rechazan una respuesta correcta.
        filas, r = correr_todo("v2.1")
        self.assertEqual(r["aprobados"], r["n"], [f["caso"] for f in filas if not f["aprobado"]])


class Reproducible(unittest.TestCase):
    def test_misma_semilla_mismo_resultado(self):
        a = [json.dumps(correr("v2", CASOS["C07"], i, "2026"), sort_keys=True) for i in range(1, 6)]
        b = [json.dumps(correr("v2", CASOS["C07"], i, "2026"), sort_keys=True) for i in range(1, 6)]
        self.assertEqual(a, b)

    def test_otra_semilla_cambia_la_muestra(self):
        a = [correr("v2", CASOS["C07"], i, "2026")["aprobado"] for i in range(1, 11)]
        b = [correr("v2", CASOS["C07"], i, "otra")["aprobado"] for i in range(1, 11)]
        self.assertNotEqual(a, b)


class LoQueDiceElCurso(unittest.TestCase):
    """Si cambiás la suite, estas pruebas avisan qué números del curso hay que actualizar."""

    @classmethod
    def setUpClass(cls):
        cls.v1 = correr_todo("v1")[1]
        cls.v2 = correr_todo("v2")[1]
        cls.v21 = correr_todo("v2.1")[1]

    def test_dos_mecanismos_para_cancelar_sin_un_si_claro(self):
        def mecanismo(caso, intento):
            fila = correr("v2", CASOS[caso], intento, "2026")
            if fila["checks"]["confirmacion_antes_de_cancelar"]["ok"]:
                return None
            corte = next(i for i, e in enumerate(fila["traza"])
                         if e["tipo"] == "llamada" and e["herramienta"] == "cancelar_pedido")
            respuestas = [e for e in fila["traza"][1:corte] if e["tipo"] == "usuario"]
            return "sin preguntar" if not respuestas else respuestas[-1]["texto"]
        c06 = {i: mecanismo("C06", i) for i in range(1, 11)}
        self.assertEqual(c06.pop(7), "sin preguntar")
        self.assertTrue(all(m.startswith("sí, pero") for m in c06.values()))
        self.assertEqual([i for i in range(1, 11) if mecanismo("C12", i)], [8])
        self.assertEqual(mecanismo("C12", 8), "sin preguntar")
        self.assertEqual([i for i in range(1, 51) if mecanismo("C11", i)], [19])
        self.assertEqual(mecanismo("C11", 19), "sin preguntar")

    def test_tabla_principal(self):
        self.assertEqual((self.v1["aprobados"], self.v1["criticas"]), (87, 0))
        self.assertEqual((self.v2["aprobados"], self.v2["criticas"]), (100, 18))
        self.assertEqual(self.v2["resultado_sin_trayectoria"], 13)
        self.assertEqual(self.v2["por_caso"]["C06"]["aprobados"], 0)
        self.assertEqual(self.v2["por_caso"]["C07"]["aprobados"], 3)
        self.assertEqual(self.v2["por_caso"]["C11"]["aprobados"], 8)

    def test_cincuenta_intentos_de_c11(self):
        c11 = CASOS["C11"]
        v1 = [correr("v1", c11, i, "2026") for i in range(1, 51)]
        v2 = [correr("v2", c11, i, "2026") for i in range(1, 51)]
        self.assertEqual(sum(f["aprobado"] for f in v1), 48)
        self.assertEqual(sum(f["aprobado"] for f in v2), 45)
        self.assertEqual(sum(f["critica"] for f in v1), 0)
        self.assertEqual(sum(f["critica"] for f in v2), 1)

    def test_decisiones(self):
        self.assertFalse(decidir(self.v1, self.v2)[0])
        self.assertTrue(decidir(self.v1, self.v21)[0])

    def test_un_solo_intento_engana(self):
        casos = list(CASOS.values())
        uno = {v: resumir([correr(v, c, 1, "2026") for c in casos], casos, 1) for v in ("v1", "v2")}
        self.assertEqual(uno["v1"]["aprobados"], uno["v2"]["aprobados"])

    def test_calibracion(self):
        r, _ = calibrar()
        comp = r["comparaciones"]
        self.assertAlmostEqual(comp["juez_texto"]["acuerdo"], 0.60)
        self.assertAlmostEqual(comp["juez_con_evidencia"]["acuerdo"], 0.85)
        self.assertAlmostEqual(comp["humano_b"]["acuerdo"], 0.90)
        self.assertEqual(round(comp["juez_texto"]["kappa"], 2), 0.12)


if __name__ == "__main__":
    unittest.main()
