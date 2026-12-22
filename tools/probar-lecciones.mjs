// Ejecutar desde la raíz, igual que tools/validar.mjs. CI clona la app dentro del curso.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import test from "node:test";

const app = resolve(process.argv[2] ?? "../app");
const practica = "bloque-02-practica.en.md";

function validar(cwd) {
  const r = spawnSync(process.execPath, [resolve("tools/validar.mjs"), app], { cwd, encoding: "utf8" });
  if (r.error) throw r.error;
  return r;
}

function probar(nombre, archivo, cambiar, diagnostico) {
  test(nombre, t => {
    const dir = mkdtempSync(join(tmpdir(), "evals-lecciones-"));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    cpSync(resolve("."), dir, {
      recursive: true,
      filter: ruta => ruta !== resolve(".git") && ruta !== app,
    });
    const control = validar(dir);
    assert.equal(control.status, 0, control.stderr);

    const ruta = join(dir, archivo);
    const texto = readFileSync(ruta, "utf8");
    const modificado = cambiar(texto);
    assert.notEqual(modificado, texto, "La mutación no cambió " + archivo);
    rmSync(ruta);
    writeFileSync(ruta, modificado, { flag: "wx" });

    const r = validar(dir);
    assert.equal(r.status, 1, "Se esperaba rechazo de " + nombre + "\n" + r.stdout + r.stderr);
    const fallo = r.stderr.split("\n").find(linea => linea.startsWith("AssertionError [ERR_ASSERTION]: "));
    assert(fallo?.includes(ruta) && diagnostico.test(fallo), r.stderr);
    t.diagnostic(fallo);
  });
}

probar("lecciones.json vacío", "lecciones.json", () => "{}", /objeto no vacío/);
probar("práctica sin huella", practica, texto => texto.replace(/^original:.*\n/m, ""), /le falta un frontmatter/);
probar("práctica con huella inválida", practica,
  texto => texto.replace(/^original: (\w)/m, (_, c) => "original: " + (c === "0" ? "1" : "0")),
  /· desactualizada ·/);
