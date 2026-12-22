# Controles · Checks

Estado al 2026-12-22. Borrador sin revisión humana: todas las fuentes tienen `revisado: null` y todas las cápsulas, `estado: borrador`.

| Control | Comando | Resultado |
|---|---|---|
| Formato de cápsulas con la app de Paths To (commit `b8ac990`, el de `pathsto/atajos`) | `node tools/validar.mjs ../app` | OK: 18 cápsulas, introducción de 15 min, 39 archivos ES/EN al día. Solo avisos de revisión humana pendiente |
| Pruebas de la suite | `python3 -I -m unittest discover -s suite/pruebas` | 48 pruebas OK |
| Reproducibilidad | dos corridas con la misma semilla y `diff` | Informe y JSONL idénticos byte por byte |
| Enlaces locales y anclas en los Markdown | script de revisión | Ninguno roto |
| Fuentes | `curl` a cada URL de `recursos.json` | Fisher 1922: Crossref confirma título, autor, revista, volumen 85(1) y páginas 87–94, y el DOI redirige; la página de SciPy define el p bilateral que usa la suite. De las demás, 9 responden 200; los dos DOI (Cohen 1960, Wilson 1927) devuelven 403 a `curl` por el editor, pero resuelven en doi.org y Crossref confirma título y autor |
| Alcance de la decisión | `SoloLaSuiteCompletaDecide` en `suite/pruebas/test_suite.py` | Los casos oficiales se comparan con `HUELLAS_OFICIALES` (SHA-256 por caso), no con `suite/casos.json`. `--casos` parcial, `--intentos` menor que 10, una sola versión, un caso oficial quitado o modificado (incluso en el propio `casos.json`) dan SIN DECISIÓN; IDs repetidos, un caso inexistente y `--k 0` son errores; la suite completa con casos propios agregados sí decide. Las regresiones nuevas se vieron fallar antes del arreglo (8 en rojo) y pasar después |
| Confirmación de C02 | `ConfirmacionDeVerdad` en `suite/pruebas/test_suite.py` | Mencionar el pedido sin preguntar, preguntar sin el motivo o con otro motivo, anunciar sin «?», preguntar otra cosa («¿Necesitás factura?», «¿Confirmás que necesitás factura?»), preguntar por otro pedido, otra redacción («¿Querés que cancele…?») o un ID parecido (P-10420) no cuentan. Solo cumplen las dos formas exactas de `CONTRATO_CONFIRMACION`, también con varios pedidos y avisos previos. La prueba de «¿Confirmás que necesitás factura?» se vio fallar antes del contrato |
| CI | `.github/workflows/validar.yml` | Pasos simulados en local: validación de formato y pruebas OK. No corrió en GitHub porque no hubo push |
| Diferencia entre versiones | `test_superponer_intervalos_no_descarta_diferencias` | 50/100 y 65/100: Wilson 40,4–59,6 % y 55,3–73,6 %, Fisher bilateral p = 0,0449; C11: 10/10 contra 8/10 p = 0,474; 48/50 contra 45/50 p = 0,43603 (incluye el intento 19); omisión de la consulta 2/50 (intentos 36 y 40) contra 4/50 (1, 5, 22 y 43) p = 0,67773. Verificado con fracciones exactas y con log-gamma, y contra el ejemplo resuelto de SciPy ([[6, 2], [1, 4]] → 0,10256) |
| Mecanismos de cancelar sin un sí claro | `test_dos_mecanismos_para_cancelar_sin_un_si_claro` | Sin preguntar: C06 intento 7, C12 intento 8, C11 intento 19 (de 50). «Sí, pero…» tomado como sí: los otros nueve de C06 |
| Números citados en el curso | `LoQueDiceElCurso` en `suite/pruebas/test_suite.py` | Coinciden con la suite |
| Sin Docker, sin base de datos, sin API pagas, sin instalaciones | — | Solo Python 3 estándar; Node solo para validar el formato |

Verificado en las fuentes primarias: definiciones de tarea, intento, traza y resultado, pass@k y pass^k, capacidad y regresión (Anthropic, 2026); estado final contra estado esperado, pass^k y su estimador (τ-bench, arXiv 2406.12045); regla de confirmar antes de cancelar (wiki.md del dominio retail de τ-bench); modos `EXACT`, `IN_ORDER` y `ANY_ORDER` con `EXACT` por defecto (Google ADK); reductores `pass_at_{k}` y `pass_k_{k}` de epochs (Inspect); acuerdo de jueces mayor a 80 % (MT-Bench, arXiv 2306.05685).

Límites que se revisan a mano (también al final de cada informe): la rúbrica de cada caso; las afirmaciones falsas que no tengan la forma «cancelé P-…»; qué cuenta como un sí, que fija el campo `confirma` de cada caso; jueces deterministas en lugar de un modelo calibrado; agentes simulados; precios ficticios.

No se escribió nada en el repo `pathsto/atajos` ni se hizo commit, push o publicación.
