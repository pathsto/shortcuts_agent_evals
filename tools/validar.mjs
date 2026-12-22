// Valida este atajo como un curso independiente con las herramientas de la app de Paths To.
// Uso, desde la raíz del curso: node tools/validar.mjs ../app
// Toma las reglas de tools/validar.mjs del repo pathsto/atajos y les cambia el repo esperado.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.argv[2] ?? "../app");
const herramienta = nombre => import(pathToFileURL(join(app, "tools", nombre + ".mjs")));
const { validarContenido } = await herramienta("validar");
const { extraer, tipoJson, frontmatter } = await herramienta("idiomas");
const leer = ruta => readFileSync(ruta, "utf8");
const json = ruta => JSON.parse(leer(ruta));
const REPO = "pathsto/shortcuts_agent_evals";

// La app acepta traducciones parciales; acá pedimos todos los campos en los dos idiomas.
function comprobarTextos(original, ingles, ruta) {
  if (typeof original === "string") {
    assert(typeof ingles === "string" && ingles.trim(), ruta);
    return;
  }
  if (Array.isArray(original)) {
    assert(Array.isArray(ingles) && ingles.length === original.length, ruta);
    original.forEach((v, i) => comprobarTextos(v, ingles[i], ruta + "." + i));
    return;
  }
  assert.deepEqual(Object.keys(ingles).sort(), Object.keys(original).sort(), ruta);
  for (const [clave, valor] of Object.entries(original))
    comprobarTextos(valor, ingles[clave], ruta + "." + clave);
}

const dir = resolve(".");
const plan = json(join(dir, "capsulas.json"));
assert.equal(plan.repo, REPO);
assert.equal(plan.licencia, "CC-BY-SA-4.0");
assert.deepEqual(plan.idiomas, ["es", "en"]);
const { errores, avisos, traducciones } = validarContenido(dir, plan.repo, new Map());
for (const aviso of avisos) console.warn(aviso);
assert(!errores.length, errores.join("\n"));
for (const unidad of plan.unidades)
  for (const pieza of unidad.capsulas) assert(pieza.carpeta, pieza.titulo);

let archivos = 0;
for (const unidad of traducciones) {
  for (const archivo of unidad.archivos) {
    archivos++;
    const ruta = join(unidad.dir, archivo.traduccion);
    assert.equal(archivo.estado, "al-dia", ruta + " · " + archivo.estado + " · " + archivo.huella);
    assert(!archivo.avisos.length, ruta + " · " + archivo.avisos.join(", "));
    if (ruta.endsWith(".md")) {
      assert(frontmatter(leer(ruta)).cuerpo.trim(), ruta);
      continue;
    }
    const original = json(join(unidad.dir, archivo.archivo));
    const { original: marca, ...textos } = json(ruta);
    comprobarTextos(extraer(tipoJson(archivo.archivo), original), textos, ruta);
    if (archivo.archivo === "capsula.json") {
      assert([2, 3].includes(original.minutos), ruta);
      assert.equal(original.preguntas.length, 1, ruta);
    }
  }
}
const minutos = plan.unidades.flatMap(u => u.capsulas.map(c =>
  json(join(dir, "unidades", String(u.numero).padStart(2, "0") + "-" + u.id, c.carpeta, "capsula.json")).minutos));
const intro = plan.unidades[0].capsulas.map((c, i) => minutos[i]).reduce((a, b) => a + b, 0);
assert.equal(intro, 15, "la introducción tiene que sumar 15 minutos");
console.log(`${plan.id} · ${minutos.length} cápsulas · introducción ${intro} min · ${archivos} archivos ES/EN al día · OK`);
