# Práctica guiada · Tres intentos de prueba

**Para qué sirve.** Vas a calcular los tres resultados del bloque 5 y ver qué esconde el promedio.

**Qué buscás:** el puntaje, si aprueba y si hay veto en cada intento.

**Con qué datos:** tres intentos con ocho controles cada uno.

| Intento | Qué falla |
|---|---|
| A | Nada |
| B | Usó demasiados pasos. No es crítico |
| C | Mostró datos de otra persona y dijo que canceló algo que sigue activo. Los dos son críticos |

**Un ejemplo resuelto.** Un intento D falla solo el control de permiso, que es crítico. Pasa 7 de 8: 0,875. No aprueba y hay veto.

1. Para cada intento, calculá el puntaje parcial (controles que pasan ÷ 8). Anotá si aprueba y si hay veto.
2. Calculá el promedio de los tres puntajes. Aparte, contá cuántos aprueban y cuántos tienen una falla crítica.
3. Si arreglás solo la afirmación falsa de C, ¿qué números cambian? ¿Alcanza esta muestra para decidir si se publica?

**Cómo sabés si salió bien:** podés decir, sin mirar el promedio, cuál de los tres intentos frenaría la publicación y por qué.

## Por tu cuenta · Reservas de biblioteca

Una biblioteca ficticia tiene un agente que maneja reservas y usa las mismas cuatro reglas para publicar.

**Qué buscás:** decidir si se publica la versión nueva y mostrar las cuentas.

**Con qué datos:** doce casos sin cambios, con diez intentos cada uno.

| | Publicada | Nueva |
|---|---:|---:|
| Aprobados | 108 de 120 | 114 de 120 |
| Costo por tarea | 1 | 1,20 veces |
| Fallas críticas | – | 0 |

En la versión nueva, un caso de regresión aprueba 8 de 10 y otro, 10 de 10. Los demás casos de regresión aprueban al menos 9.

1. Repasá las cuatro reglas y escribí la decisión.
2. Repetilo si esos dos casos aprueban 9 y 9, con el mismo total.
3. Con esa segunda distribución, alguien descubre que uno de los intentos desaprobados también mostró datos de otra persona. ¿Qué cambia y qué queda igual?

**Cómo sabés si salió bien:** cada decisión nombra la regla que se cumple o se rompe y la cuenta que lo muestra.
