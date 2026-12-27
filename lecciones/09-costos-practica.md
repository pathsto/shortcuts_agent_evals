# Con guía: mové el límite en papel

**Para qué sirve.** Vas a ver cómo unos pasos de más cambian el costo, y cómo la decisión depende de qué costo mirás.

**Qué buscás:** saber si una variante del agente cumple el límite de costo.

**Un ejemplo resuelto.** Leer 1000 tokens más, a 3 dólares el millón, cuesta 1000 × 3 / 1 000 000 = 0,003 dólares.

**Primera parte: los pasos.** La variante lee 1200 tokens de instrucciones en cada paso. Un intento pasa de dos pasos a cinco. ¿Cuánto más cuesta, contando solo la relectura de las instrucciones?

**Segunda parte: el límite.** Aprueba los 120 intentos y cumple las demás reglas.

| | Por tarea (USD) | Por éxito (USD) |
|---|---:|---:|
| Publicada (`v1`) | 0,00959 | 0,01323 |
| Variante | 0,01460 | Calculalo |

1. Dividí el costo por tarea de la variante por el de la publicada. ¿Cumple el límite de 1,25? Si da justo 1,25, vale. Compará antes de redondear.
2. ¿Y si el límite fuera 1,55?
3. ¿Y si el límite de 1,25 fuera sobre el costo por éxito?

**Cómo sabés si salió bien:** podés decir qué pregunta contesta cada límite, además de si se cumple.

## Sin ayuda: ordenar devoluciones

**Qué buscás:** recomendar una de dos versiones de un agente que ordena pedidos de devolución.

**Con qué datos:** son inventados. Las dos procesan las mismas 200 solicitudes y ninguna tiene fallas críticas.

| Versión | Gasto total (USD) | Aprobadas | Tiempo total |
|---|---:|---:|---:|
| A, la actual | 16 | 120 | 360 s |
| B | 20 | 180 | 450 s |

**Los límites:** el gasto por tarea puede ser hasta 1,25 veces el de A, y el trabajo por éxito, hasta 2,6 segundos.

1. Calculá costo y tiempo, por tarea y por éxito, de cada versión.
2. Recomendá una según los dos límites.
3. ¿Podés prometer que el 95 % de las solicitudes va a terminar en 2,6 segundos o menos?

**Cómo sabés si salió bien:** tu tabla tiene ocho números, y para la 3 explicás qué dato falta o qué muestra el que tenés.

# Otra práctica: fotos antiguas en una biblioteca

**Qué buscás:** decidir cuál de dos versiones conviene cuando cada error además cuesta trabajo de una persona.

**La situación.** Unas bibliotecas usan un agente para catalogar fotos históricas. Un intento sale bien si la ficha que arma tiene bien la fecha, el autor y el lugar. Todo es inventado, y estas versiones A y B no son las de las devoluciones.

**Con qué datos:** las dos versiones recibieron las mismas fotos.

| Versión | Intentos | Éxitos | Costo total del agente (USD) |
|---|---:|---:|---:|
| A | 80 | 40 | 160 |
| B | 80 | 64 | 240 |

- El costo total incluye todos los intentos: los que salieron bien, los que salieron mal y los repetidos. Por eso 80 cuenta intentos, no fotos.
- Cada intento que sale mal lo revisa una persona, y eso cuesta **5 USD**. Se paga aunque después un nuevo intento con la misma foto salga bien. No está en la tabla.
- **Presupuesto:** hasta **330 USD** por versión, sumando agente y revisiones. Entre las que entran, se elige la más barata.

## Consignas

1. Calculá el costo por tarea y el costo por éxito de cada versión. Escribí qué dividís por qué.
2. Ordená las versiones de más barata a más cara según cada costo. ¿Por qué cambia el orden?
3. Sumá las revisiones y recomendá una versión.
4. Elegí un dato que, si fuera otro, cambiaría tu recomendación. Mostralo con una cuenta.
5. ¿Qué escribirías como costo por éxito si una versión no tuviera ninguno?

Usá dos decimales para los costos por tarea y por éxito. Redondeá solo al final.

**Cómo sabés si salió bien:** la recomendación sale de comparar los totales con 330, no de un solo cociente. En la solución hay una tabla para revisar tu respuesta.
