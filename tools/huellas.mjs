// Anota en cada traducción la huella de su original. Usalo solo después de revisar las dos versiones.
// Uso, desde la raíz del curso: node tools/huellas.mjs ../app
import { readFileSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.argv[2] ?? "../app");
const { estadoTraducciones, huellaDe } = await import(pathToFileURL(join(app, "tools", "idiomas.mjs")));
let cambios = 0;
for (const unidad of estadoTraducciones(resolve("."), ["es", "en"])) {
  for (const a of unidad.archivos) {
    const ruta = join(unidad.dir, a.traduccion);
    const huella = huellaDe(join(unidad.dir, a.archivo));
    const texto = readFileSync(ruta, "utf8");
    const nuevo = ruta.endsWith(".md")
      ? texto.replace(/^---\noriginal: .*\n---\n/, `---\noriginal: ${huella}\n---\n`)
      : JSON.stringify({ ...JSON.parse(texto), original: huella }, null, 2) + "\n";
    if (nuevo !== texto) { writeFileSync(ruta, nuevo); cambios++; }
  }
}
console.log(`${cambios} traducciones actualizadas`);
