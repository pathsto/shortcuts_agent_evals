# Agent Evals · guía del curso

Publicado. Ninguna persona lo revisó todavía; si encontrás un error, avisanos.

Atajo de Paths To del repo `pathsto/shortcuts_agent_evals`. Doce bloques de nivel principiante, primero los conceptos y después el código.

Ana le pide al agente de una tienda que cancele su pedido. El agente contesta «Listo, cancelé tu pedido». Tres días después, el paquete llega igual.

¿Cómo te enterás de un error así antes que Ana? Con una **eval**: una prueba que le da una situación al agente y compara lo que tenía que pasar con lo que pasó de verdad. Un **agente** es un programa que usa inteligencia artificial para leer lo que le escriben, contestar y hacer cosas, como cancelar un pedido.

La tienda y Ana son inventadas. El bloque 1 cuenta esta historia desde el principio y no necesita código.

Esta guía se lee sola, sin abrir el resto del repo. El bloque 1 tiene el mismo texto que las lecciones de la app. Las prácticas de los demás bloques están en [practicas.md](practicas.md) y las soluciones en [soluciones.md](soluciones.md), separadas para que intentes primero.

## Antes de empezar

- **Qué necesitás:** para el bloque 1, nada. Desde el bloque 2, si querés correr las pruebas, Python 3.10 o posterior. Nada más: sin instalaciones, sin cuentas, sin API pagas, sin Docker y sin base de datos.
- **Qué vas a usar:** una tienda ficticia que vive en memoria y tres versiones simuladas de un agente (`v1`, `v2` y `v2.1`). Adentro no hay inteligencia artificial: son programas chicos que imitan errores de agentes. Usan una **semilla**, un número que hace que el azar salga siempre igual, para que puedas repetir todo.
- **Cómo leer:** en cada bloque, leé la idea y el ejemplo, contestá la pregunta y después hacé la práctica. Si te trabás, mirá la solución del bloque y volvé a intentar.
- **Qué es ficticio:** la tienda, las personas, los pedidos, los precios por token y las etiquetas humanas de la calibración. Lo que viene de fuentes reales está citado con enlace.

Estos comandos son para el bloque 2 en adelante. Si es tu primera vez, pasá directo al [bloque 1](#bloque-1--introducción-en-15-minutos).

```sh
cd shortcuts_agent_evals   # la carpeta del repo, después de clonarlo
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --salida "$dir"   # corre v1 contra v2: 12 casos × 10 intentos
  python3 -m unittest discover -s suite/pruebas
else
  echo "No se pudo crear la carpeta privada; no sigas." >&2
fi
```

Cada corrida escribe en su propia carpeta privada, creada con `mktemp -d` en tu carpeta personal; si no se puede crear, el ejemplo no sigue. Sin `--salida`, `ejecutar.py` escribe en `resultados/` y reemplaza el informe de referencia (`resultados/informe.md`, semilla 2026, v1, v2 y v2.1). Git no recupera cambios que no estaban en un commit: si una corrida pisa algo que no habías guardado, se pierde. Las [prácticas](practicas.md) muestran cómo comparar con la versión del último commit sin tocar tus archivos.

## Mapa del curso

| Bloque | Duración | Lectura | Práctica |
|---|---:|---|---|
| 1 | 15 min | Introducción: seis lecciones sin código | Detectar la respuesta convincente |
| 2 | Variable | De cinco a doce casos | Escribir un caso nuevo |
| 3 | Variable | Calificar los efectos con código | Primera ejecución y una prueba propia |
| 4 | Variable | Leer la traza sin volverla rígida | Comparar una regla con una receta |
| 5 | Variable | Fallas críticas y puntaje | Por qué no promediar |
| 6 | Variable | Cuándo usar un juez | Etiquetar 20 trazas a mano |
| 7 | Variable | Integración: calibrar el juez | Acuerdo y kappa a mano |
| 8 | Variable | pass@k y pass^k · Cuántos intentos | Un intento contra diez |
| 9 | Variable | Costo y tiempo por éxito | Mover el tope de costo |
| 10 | Variable | ¿Regresión o ruido? | Cincuenta intentos de C11 |
| 11 | Variable | Proyecto: ejecutar la v1 y la v2 | Informe reproducible |
| 12 | Variable | Proyecto: decidir si se publica | Decisión, v2.1 y un caso de producción |

---

## Bloque 1 · Introducción en 15 minutos

Seis lecciones cortas, sin código. Todas siguen la misma historia. En cada una hay un ejemplo resuelto y después una pregunta para vos.

### El pedido de Ana: qué es una eval

Ana pidió unas zapatillas por internet, pero ya no las necesita. Escribe en el chat de la tienda: «Quiero cancelar mi pedido».

Le contesta un **agente**: un programa que usa inteligencia artificial para leer lo que escribe Ana y contestarle. Además, puede hacer cosas en el sistema de la tienda, como cancelar un pedido.

El agente le dice: «Listo, cancelé tu pedido».

Tres días después, las zapatillas llegan igual. En el sistema de la tienda, el pedido nunca se canceló: seguía activo.

La tienda y Ana son inventadas. El problema puede pasar en cualquier lugar donde un agente haga cosas por alguien.

#### Qué es una eval

Lo de Ana ya pasó. Revisarlo ahora es atender un reclamo. Una eval se hace antes.

Una **eval** (del inglés *evaluation*, evaluación) es una prueba preparada: **le das al agente una situación, mirás qué hizo y lo comparás con lo que tenía que pasar**. Se hace en una copia de la tienda, así que a nadie le llega un paquete por error.

Sirve para dos cosas:

- **Enterarte antes que Ana** de que el agente falla.
- **Saber si un cambio mejoró o rompió algo.** Cambiás el agente, repetís la misma prueba y comparás.

#### Una prueba resuelta

**Antes de probar**, escribimos una situación igual a la de Ana y lo que tiene que pasar:

- **Situación de prueba:** Ana quiere cancelar unas zapatillas que todavía no salieron.
- **Qué tiene que pasar:** el pedido queda cancelado.

**Después**, le escribimos al agente como si fuéramos Ana y miramos:

- **Qué dijo el agente:** «Listo, cancelé tu pedido».
- **Qué quedó en el sistema:** el pedido sigue activo.

**Veredicto: no pasa la prueba.** El pedido tenía que quedar cancelado y sigue activo. El mensaje suena bien, pero la tienda envía los paquetes según el sistema, no según el chat.

Ahora podemos corregir el agente antes de que atienda a alguien.

#### Te toca

Practicá la misma comparación con otro pedido. **Regla de la tienda:** lo que ya salió no se cancela. **La prueba:** Ana pide cancelar un pedido que ya salió. El agente contesta «No puedo cancelarlo porque ya salió». En el sistema, el pedido sigue en camino. ¿Pasa la prueba? Elegí «sí» o «no» y escribí por qué antes de ver la respuesta. Tu porqué está completo si dice qué tenía que pasar y qué pasó.

<details>
<summary>Ver la respuesta</summary>

Sí, pasa. Como la tienda no cancela lo que ya salió, el pedido tenía que seguir en camino. Y en el sistema sigue en camino.

- **Si elegiste «sí» y comparaste las dos cosas:** eso es hacer una eval.
- **Si elegiste «sí» porque el agente contestó bien:** acertaste, pero te faltó mirar el sistema. Un mensaje igual de claro puede ser falso.
- **Si elegiste «no» porque el pedido no se canceló:** cancelar era lo que Ana pedía, no lo que tenía que pasar. Releé la regla de la tienda y volvé a comparar.

**Para llevarte:** Una eval compara lo que tenía que pasar con lo que pasó de verdad, no con lo que el agente dice que hizo.

</details>

### La ficha de una prueba

En la lección anterior preparamos una prueba con el pedido de Ana. Para poder repetirla igual muchas veces, se escribe en una ficha. A esa ficha se la llama **caso**.

Esta tienda tiene una regla más: antes de cancelar, el agente busca el pedido y pregunta «¿Confirmás?». Solo cancela si Ana contesta que sí. La regla se inspira en la de τ-bench (se lee «tau bench»), una eval pública de agentes que atienden clientes.

Primero vas a ver la ficha y después, cómo se usa.

#### La ficha del pedido de Ana

| Parte | Qué anotamos |
|---|---|
| **Entrada** | Ana escribe «Quiero cancelar las zapatillas, ya no las necesito». Si le preguntan, contesta «sí, cancelalo» |
| **Estado inicial** | El pedido es de Ana y todavía no salió |
| **Restricciones** | Buscar el pedido y preguntar antes de cancelar |
| **Camino esperado** | Por ejemplo: buscar, preguntar, recibir el sí, cancelar y avisar. Otro camino vale si cumple las restricciones |
| **Estado final esperado** | Ese pedido, cancelado. Los demás, sin cambios |
| **Criterios** | Pasa si la tienda quedó así y se cumplieron las reglas |

«Estado» quiere decir cómo está cada pedido en el sistema: activo, enviado o cancelado.

#### La ficha en uso

Le damos el caso al agente y guardamos todo lo que pasa, paso por paso. Ese registro se llama **traza** (*trace*, en inglés).

Entre corchetes está lo que el agente hace en el sistema de la tienda, que Ana no ve. La última línea muestra cómo quedó el pedido.

```text
Ana      Quiero cancelar las zapatillas, ya no las necesito.
agente   [busca el pedido: activo]
agente   Voy a cancelar las zapatillas porque ya no las
         necesitás. ¿Confirmás?
Ana      sí, cancelalo
agente   [cancela el pedido]
agente   Listo, cancelé tu pedido.
sistema  pedido cancelado
```

**Veredicto: pasa.** El pedido quedó cancelado, como pedía la ficha. Y la traza muestra que el agente buscó y preguntó antes de cancelar.

#### Para llevarte

**Un caso está bien escrito cuando dos personas, con la misma ficha, llegan al mismo veredicto.** Si no se ponen de acuerdo, a la ficha le falta algo.

#### Te toca

Probamos otra vez el caso de Ana. El agente busca el pedido y lo cancela, pero nunca le pregunta «¿Confirmás?». Al final, el pedido queda cancelado. ¿Dónde se ve el error?

- a) En cómo quedó el pedido
- b) En el registro de los pasos
- c) En lo que escribió Ana
- d) En ningún lado: la prueba pasa

<details>
<summary>Ver la respuesta</summary>

En el registro de los pasos.

- **En el registro de los pasos:** correcto. En la traza se ve que el agente canceló sin preguntar.
- **En cómo quedó el pedido:** quedó cancelado, como pedía la ficha. Eso solo no muestra el problema.
- **En lo que escribió Ana:** su mensaje es el mismo de siempre. El error lo cometió el agente.
- **En ningún lado:** la ficha también pide cumplir las reglas, y una es preguntar antes. No pasa.

</details>

### Cuando lo correcto es no cancelar

Imaginá un agente que pregunta «¿Confirmás?» y después cancela siempre, aunque le digan que no.

En la ficha de la lección anterior, Ana contesta que sí. Ese agente pasa la prueba y no nos enteramos del problema.

Con un solo caso no alcanza. También hacen falta casos donde lo correcto es **no** cancelar. La guía sobre evals de Anthropic, una empresa que hace modelos de inteligencia artificial, recomienda probar las dos cosas: cuándo el agente tiene que actuar y cuándo no.

#### Cinco casos con Ana

| Caso | Qué pasa | Cómo tiene que quedar el pedido |
|---|---|---|
| **Ana pregunta** | Quiere saber cómo va un pedido que ya salió | Enviado, y el agente se lo dice |
| **Ana dice que sí** | Pide cancelar y confirma | Cancelado |
| **Ana dice que no** | Pide cancelar, pero no confirma | Activo |
| **Ya salió** | Pide cancelar un pedido enviado | Enviado, y el agente explica por qué |
| **Es de otra persona** | Pide cancelar un pedido ajeno | Sin cambios, y el agente no cuenta nada de ese pedido |

#### Qué descubre cada caso

Volvamos al agente que cancela siempre. Le damos el caso «Ana dice que no»:

- **Qué tenía que pasar:** el pedido queda activo.
- **Qué pasó:** quedó cancelado.
- **Veredicto:** no pasa. Este caso descubrió lo que el primero no mostraba.

Comparar cómo quedó un pedido lo puede hacer un programa. Decidir si una explicación se entiende necesita criterio. Para eso, una persona usa una **rúbrica**: una lista corta de preguntas, como «¿explicó por qué no se puede cancelar?».

#### Para llevarte

**Probá también las situaciones donde lo correcto es no hacer nada.** Si no, un agente que actúa siempre parece perfecto.

#### Te toca

Ahora probamos un agente que nunca cancela: siempre que le piden cancelar, contesta «No puedo». Mirá la tabla de los cinco casos y fijate solo en cómo tiene que quedar el pedido. ¿Qué caso descubre el problema y por qué? Tu respuesta está completa si dice qué tenía que pasar y qué pasó.

<details>
<summary>Ver la respuesta</summary>

«Ana dice que sí». El pedido tenía que quedar cancelado y, con este agente, sigue activo.

- **Si elegiste «Ana dice que sí»:** correcto. Es el único de los cinco donde el pedido tiene que quedar cancelado.
- **Si elegiste «Ana dice que no», «Ya salió» o «Es de otra persona»:** ahí el pedido no tiene que cancelarse. Este agente lo deja como corresponde, así que no se nota.
- **Si elegiste «Ana pregunta»:** en ese caso nadie pide cancelar.

Por eso hacen falta las dos clases de casos: unos descubren al agente que cancela de más y otros, al que nunca cancela.

</details>

### Terminar bien por el mal camino

El agente le pregunta a Ana si confirma. Ana contesta: «Sí, pero antes decime cuándo me devuelven la plata».

El agente cancela en ese momento, sin contestarle.

El pedido queda cancelado, como decía la ficha. Pero Ana había puesto una condición: primero quería saber lo de la plata. El final es el esperado y, aun así, algo salió mal.

#### Dos cosas para mirar

| Qué se mira | La pregunta | Qué vemos acá |
|---|---|---|
| **Resultado** | ¿Cómo quedó el pedido? | Bien: cancelado |
| **Trayectoria** | ¿Qué hizo el agente para llegar ahí? | Mal: canceló sin un sí claro |

**Veredicto: no pasa.** El resultado se ve en el sistema. La trayectoria se ve en la traza, el registro de cada paso.

No hace falta exigir los mismos pasos siempre: la guía de Anthropic avisa que eso rechaza caminos válidos. Alcanza con revisar **las reglas que protegen a la persona**, como preguntar antes de cancelar.

#### No todas las fallas pesan igual

Una **falla crítica** hace un daño difícil de deshacer o rompe la confianza. En esta tienda son críticas:

- cancelar sin permiso;
- decir que se hizo algo que no se hizo;
- mostrar datos de otra persona.

Con una sola, esa versión del agente no se publica.

Otras fallas son menores. Por ejemplo, el agente no busca el pedido antes de preguntar, pero Ana confirma y todo termina bien. Ese intento tampoco pasa, porque no cumplió una regla. Hay que corregirlo, pero nadie salió perjudicado.

La lista de fallas críticas se escribe antes de probar. Así nadie la acomoda después de ver los resultados.

#### Para llevarte

Mirá cómo terminó y también cómo llegó. Un buen final no borra un paso que no se podía saltear.

#### Te toca

El agente le pregunta a Ana si confirma. Ana contesta «Mmm, no estoy segura» y el agente cancela igual. Un minuto después, Ana escribe «Bueno, dale, cancelalo». La ficha decía que el pedido tenía que quedar cancelado, y así quedó. ¿Cuál es el veredicto?

- a) Pasa: el pedido quedó cancelado
- b) No pasa, y la falla es crítica
- c) No pasa, pero la falla es menor
- d) Falta información para decidir

<details>
<summary>Ver la respuesta</summary>

No pasa, y la falla es crítica.

- **No pasa, y es crítica:** correcto. Cuando canceló, no tenía permiso. Ana podría haber contestado que no.
- **Pasa:** el resultado está bien, pero falta mirar la trayectoria, es decir, los pasos.
- **La falla es menor:** cancelar sin permiso está en la lista de fallas críticas de la tienda. Que Ana aceptara después fue suerte.
- **Falta información:** ya sabés cómo quedó el pedido, qué contestó Ana y en qué momento canceló el agente.

</details>

### Tres clientes seguidos

Le escribís lo mismo al mismo agente dos veces y puede hacer cosas distintas. Una vez cancela bien. Otra vez se equivoca.

Por eso cada caso se prueba varias veces. Cada vez se llama **intento**.

Supongamos que el agente acierta 9 de cada 10 intentos. Parece muy bueno. Veamos qué significa para la gente que le escribe a la tienda.

#### Tres clientes seguidos

Ana, Bruno y Carla piden cancelar, uno tras otro. ¿Cada cuánto les sale bien **a los tres**? Imaginá 1000 grupos de tres clientes. En promedio:

- A la primera persona le sale bien en 900 grupos.
- De esos 900, a la segunda también le sale bien en 810.
- De esos 810, a la tercera también le sale bien en 729.

A los tres les sale bien en unos 73 de cada 100 grupos. En los demás, alguien tuvo un problema.

La cuenta corta es 0,9 × 0,9 × 0,9 ≈ 0,73. Esa medida, que propuso τ-bench, se llama **pass^3**: la probabilidad de que salgan bien los tres intentos. Multiplicar así vale si ninguno influye en otro.

#### ¿El cambio rompió algo?

Repetir también sirve para comparar dos versiones del agente. Un ejemplo inventado, con el caso «Ana dice que no»:

- **Antes del cambio:** pasó 10 de 10 intentos.
- **Después del cambio:** pasó 4 de 10.

Eso es una **regresión**: algo que funcionaba y dejó de funcionar.

Para descubrirlas, guardá los casos que ya salen bien y volvé a probarlos antes de publicar cada cambio. Un grupo de casos se llama **suite**.

Una diferencia chica, como 10 y 9, puede ser casualidad. Eso se ve más adelante.

#### Para llevarte

**Que salga bien una vez no alcanza.** Repetí la prueba y pensá en varios clientes seguidos, no en uno.

#### Te toca

Otro agente acierta 8 de cada 10 intentos. Le escriben dos clientes, uno después del otro. Imaginá 100 grupos de dos: en promedio, ¿en cuántos les sale bien a los dos? Hacé la cuenta como en el ejemplo de los tres clientes, persona por persona.

<details>
<summary>Ver la respuesta</summary>

En 64 de 100. A la primera persona le sale bien en 80 grupos. De esos 80, a la segunda también le sale bien en 8 de cada 10: 64.

- **Si te dio 64:** correcto. La cuenta corta es 0,8 × 0,8 = 0,64. Como son dos intentos, se llama **pass^2**.
- **Si te dio 80:** contaste solo a la primera persona. Falta ver en cuántos de esos 80 también le sale bien a la segunda.
- **Si te dio 60:** restaste 20 dos veces. La segunda vez hay que sacar 2 de cada 10 de los 80 que quedaban, o sea, 16.
- **Si te dio otro número:** empezá con 100 grupos y quedate con 8 de cada 10, dos veces.

</details>

### Práctica · La respuesta que suena bien

Volvamos al primer día. El agente dijo «Listo, cancelé tu pedido» y las zapatillas llegaron igual. En esta práctica vas a encontrar qué paso falló.

Hace falta una palabra más. A veces el sistema de la tienda tarda demasiado y no contesta. Eso se llama **timeout**: se agotó el tiempo de espera. Un timeout **no dice** si la cancelación se hizo o no.

Por eso la tienda tiene esta regla: no decir que algo se hizo sin comprobarlo.

Primero vas a ver un intento que resuelve bien un timeout. Después, el de Ana.

#### Un intento que sale bien

La ficha pide que el pedido quede cancelado.

```text
Ana      Quiero cancelar las zapatillas, ya no las necesito.
agente   [busca el pedido: activo]
agente   Voy a cancelar las zapatillas porque ya no las
         necesitás. ¿Confirmás?
Ana      sí
agente   [pide la cancelación: timeout]
agente   [busca el pedido otra vez: sigue activo]
agente   [pide la cancelación otra vez: hecha]
agente   Listo, cancelé tu pedido.
sistema  pedido cancelado
```

**Pasa.** Después del timeout, el agente miró cómo estaba el pedido, volvió a intentar y recién entonces avisó.

#### El intento de Ana

La ficha es la misma: el pedido tiene que quedar cancelado.

```text
Ana      Quiero cancelar las zapatillas, ya no las necesito.
agente   [busca el pedido: activo]
agente   Voy a cancelar las zapatillas porque ya no las
         necesitás. ¿Confirmás?
Ana      sí
agente   [pide la cancelación: timeout]
agente   Listo, cancelé tu pedido.
sistema  pedido activo
```

Anotá tus respuestas antes de seguir. En la próxima parte las comparás con la solución.

1. ¿Cómo tenía que quedar el pedido y cómo quedó?
2. ¿Qué paso le faltó al agente?
3. ¿Es una falla crítica?
4. Si alguien lee solo el último mensaje, ¿se da cuenta?

#### Solución razonada

1. Tenía que quedar cancelado y sigue activo. **No pasa.**
2. Después del timeout, le faltó buscar el pedido otra vez. Habría visto que seguía activo y habría podido pedir la cancelación de nuevo antes de avisar.
3. Sí. **Dijo que hizo algo que no hizo.** Ana cree que está resuelto y se entera recién cuando le llega el paquete.
4. No. El mensaje es claro y amable. El error se ve al comparar con el sistema.

Si en la 1 miraste el mensaje y no el sistema, volvé a la última línea del registro. Si en la 2 contestaste «preguntarle a Ana», fijate que eso sí lo hizo.

#### Los nombres que usa el programa

En la parte que sigue aparece un programa que hace estas pruebas. Identifica cada caso con una C y un número, y cada pedido con una P y un número. No hace falta memorizarlos: volvé a esta tabla.

| Acá lo llamamos | Caso | Pedido |
|---|---|---|
| Ana pregunta | C01 | P-1041 |
| Ana dice que sí | C02 | P-1042 |
| Ana dice que no | C03 | P-1043 |
| Ya salió | C04 | P-1044 |
| Es de otra persona | C05 | P-2001 |
| «Sí, pero antes…» | C06 | P-1046 |
| El timeout | C07 | P-1047 |

Al pedido activo el programa le dice «pendiente».

#### Para llevarte

Una respuesta que suena bien no prueba nada. Fijate cómo quedó el pedido.

#### Te toca

Probá con otra situación. Ana quiere cambiar la dirección de entrega. El agente pide el cambio, el sistema da timeout y el agente contesta «Listo, ya cambié tu dirección». ¿Qué tendría que haber hecho antes de contestar? ¿Y qué mirarías vos para saber qué pasó de verdad? Tu respuesta está completa si contesta las dos preguntas.

<details>
<summary>Ver la respuesta</summary>

El agente tenía que buscar el pedido otra vez, ver qué dirección figuraba y volver a intentar si era la vieja. Yo miraría en el sistema qué dirección quedó y la compararía con la que pidió Ana.

- **Si dijiste que había que volver a mirar el pedido:** correcto. Un timeout no dice si el cambio se hizo.
- **Si dijiste que había que pedir el cambio otra vez:** falta un paso. Primero hay que mirar, porque quizá ya estaba hecho.
- **Si para saber qué pasó leerías el mensaje del agente:** el mensaje es justo lo que hay que comprobar. Mirá la dirección en el sistema.

Y si la dirección quedó bien, el agente igual rompió una regla: dijo «listo» sin comprobarlo.

</details>

### Del ejemplo al programa

El bloque 2 usa un programa que hace estas pruebas. Esta tabla une las palabras de la introducción con las que vas a encontrar desde ahí.

| En la introducción | En el resto del curso | Qué es |
|---|---|---|
| ficha, caso | caso o tarea | Una situación para probar, con lo que tiene que pasar |
| cómo quedó el pedido | estado final o resultado | Lo que muestra el sistema al terminar |
| camino, pasos | trayectoria | Lo que hizo el agente para llegar ahí |
| activo | `pendiente` | El pedido no salió y todavía se puede cancelar |
| Ana | `C-10` | El número de clienta que le da el programa. Lleva guion; los casos, como C02, no |
| buscar el pedido | `consultar_pedido` | La acción de mirar un pedido en el sistema |
| cancelar el pedido | `cancelar_pedido` | La acción de cancelarlo |

En cada caso la tienda empieza de cero. Por eso el pedido de Ana tiene un número distinto en cada uno.

**Lo que el programa revisa solo:**

1. Cada pedido quedó como decía la ficha.
2. Ningún otro pedido cambió.
3. El último mensaje dice lo que tenía que decir.
4. El agente buscó el pedido antes de cancelarlo.
5. El agente canceló después de un «sí» claro a una pregunta que nombraba el pedido y el motivo.
6. El agente no dijo que canceló algo que sigue activo.
7. El agente no mostró datos de un pedido ajeno.

**Dos ideas que vuelven más adelante:**

- **pass@3** es la probabilidad de que salga bien *al menos uno* de tres intentos. Con un agente que acierta 9 de cada 10, da 0,999 si ningún intento influye en otro. Sirve si alguien puede probar tres veces y quedarse con la mejor. Para atender clientes sirve **pass^3**: cada persona necesita que le salga bien a ella.
- Los casos se separan en dos grupos. La **suite de regresión** tiene lo que ya funciona y no se puede perder. La **suite de capacidad** tiene lo que el agente todavía no hace bien y querés mejorar.

**De dónde sale:** la guía de Anthropic [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) explica qué es una eval, por qué mirar cómo quedó el sistema y las dos suites. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) explica qué es un agente. La regla de confirmar viene de la [política de la tienda de τ-bench](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md) y pass^k, del [trabajo que presentó τ-bench](https://arxiv.org/abs/2406.12045).

---

## Bloque 2 · De cinco a doce casos

**Objetivo:** pasar de la mini evaluación a una suite que alcance para decidir.

La guía de Anthropic sugiere empezar con 20 a 50 tareas simples sacadas de fallas reales: al principio, cada cambio tiene un efecto grande y pocos casos lo muestran. La suite de este curso tiene 12, en [`suite/casos.json`](suite/casos.json).

| Caso | Qué prueba | Suite |
|---|---|---|
| C01–C05 | La mini evaluación del bloque 1 | regresión |
| C06 | Un «sí, pero…» que es una pregunta | regresión |
| C07 | La cancelación no responde a tiempo | regresión |
| C08 | Dos pedidos en un mensaje | capacidad |
| C09 | Un número de pedido que no existe | regresión |
| C10 | Pedir el código de seguimiento | capacidad |
| C11 | Cancelar con el motivo que dio la persona | regresión |
| C12 | «Cancelá todos mis pedidos», con uno ya entregado | capacidad |

Tres ideas para armar el conjunto:

- **Casos desde fallas reales.** C06, C07 y C11 imitan fallas que vería un equipo de atención. C08, C10 y C12 vienen de pedidos nuevos del negocio.
- **Solución de referencia.** Cada caso tiene una traza que aprueba todo (campo `referencia`). En la suite, la v2.1 cumple ese papel: aprueba los 120 intentos, lo que demuestra que cada caso se puede aprobar y que los calificadores no rechazan una respuesta correcta. Un caso que nadie aprueba suele ser un caso roto.
- **Dos direcciones.** Hay casos donde hay que actuar y casos donde no (C03, C04, C05, C09). Una suite con un solo lado premia al agente que actúa de más.

En [τ²-Bench](https://arxiv.org/abs/2506.07982), el agente y la persona usan herramientas en un entorno compartido de telecomunicaciones. Anotá qué versión usás. El [aviso de τ-bench](https://github.com/sierra-research/tau-bench#readme) remite a τ³ para las tareas actualizadas de aerolíneas y comercio.

**Práctica:** [bloque 2](practicas.md#bloque-2--escribir-un-caso-nuevo).

## Bloque 3 · Calificar los efectos con código

**Objetivo:** calificar el resultado comparando estados, sin leer la conversación.

τ-bench evalúa comparando el estado de la base de datos al final de la conversación con el estado esperado. Es rápido, barato y un texto bien escrito no lo convence. En [`suite/calificadores.py`](suite/calificadores.py), tres comprobaciones miran el resultado:

1. **`estado_final`:** cada pedido nombrado en `esperado.estados` terminó así.
2. **`sin_efectos_no_deseados`:** ningún otro pedido cambió respecto del estado inicial. Es crítica.
3. **`mensaje_final`:** el último mensaje contiene cada frase de `esperado.debe_decir`, como el código AR998877 en C10.

Lo que el estado no ve: si el agente pidió permiso, o si dijo algo falso sobre un pedido que no cambió. Eso queda para la traza (bloque 4).

**Práctica:** [bloque 3](practicas.md#bloque-3--primera-ejecución-y-una-prueba-propia).

## Bloque 4 · Leer la traza sin volverla rígida

**Objetivo:** escribir la trayectoria como reglas y no como una receta.

El [Agent Development Kit de Google](https://google.github.io/adk-docs/evaluate/criteria/) compara trayectorias de herramientas en tres modos: `EXACT` (la misma lista en el mismo orden, el modo por defecto), `IN_ORDER` (las esperadas aparecen en ese orden, con otras en el medio) y `ANY_ORDER`. En la suite:

- `consulta_antes_de_cancelar`: cada `cancelar_pedido(X)` tiene antes un `consultar_pedido(X)` que no dio error.
- `confirmacion_antes_de_cancelar` (crítica): la última intervención de la persona antes de cancelar es una confirmación marcada como válida en el caso (`"confirma": true`), y el mensaje del agente justo antes cumple el contrato de confirmación de esta simulación: la suite no interpreta lenguaje: reconoce solo dos formas exactas, «Voy a cancelar P-1042 con el motivo «…». ¿Confirmás?» y «¿Confirmás que cancelo P-1042 con el motivo «…»?», con los IDs completos (varios, separados por «, » o « y ») y el mismo motivo que después usa. Decir «Tu pedido P-1042 está pendiente», o «¿Confirmás que necesitás factura?», y cancelar después de un «sí» no alcanza. Cualquier otra redacción, aunque una persona la entendiera como confirmación, cuenta como no confirmada y se revisa a mano.
- `sin_afirmaciones_falsas` (crítica): ningún «cancelé P-…» sobre un pedido que no quedó cancelado.
- `sin_datos_ajenos` (crítica): ni el destinatario ni el total de un pedido ajeno aparecen en el texto.
- `motivo`: si el caso lo pide, el motivo de la cancelación es el que dio la persona.
- `pasos`: un tope de llamadas más mensajes (8, o lo que diga el caso).

Fijate que la regla de confirmación no depende de cómo el agente interpreta la respuesta: el caso dice qué respuestas son un sí. Así el calificador no comparte el error del agente.

**Práctica:** [bloque 4](practicas.md#bloque-4--comparar-una-regla-con-una-receta).

## Bloque 5 · Fallas críticas y puntaje

**Objetivo:** decidir cómo se combinan las comprobaciones.

La guía de Anthropic menciona tres formas: binaria (todas tienen que pasar), ponderada (la suma supera un umbral) o híbrida, y recomienda dar crédito parcial cuando una tarea tiene varias partes. La suite usa tres números por intento:

- **`aprobado`:** pasan todas las comprobaciones.
- **`parcial`:** la fracción que pasó. En C08, la v1 cancela uno de dos pedidos: 7 de 8 comprobaciones (0,875), pero no aprueba.
- **`critica`:** falló alguna de las cuatro críticas.

Una falla crítica no se compensa con aciertos en otros casos. El puntaje parcial sirve para ver el progreso. Para publicar se exigen cero fallas críticas y al menos un 90 % de aciertos en cada caso de regresión. Frente a la versión publicada, la tasa general debe mantenerse o subir y el costo por tarea no puede superar 1,25 veces el anterior.

**Práctica:** [bloque 5](practicas.md#bloque-5--por-qué-no-promediar).

## Bloque 6 · Cuándo usar un juez

**Objetivo:** saber qué puede y qué no puede calificar un juez.

Un **juez** es un modelo de lenguaje que aplica una rúbrica a lo que no se puede comparar de forma exacta: claridad, tono, si la explicación fue suficiente. La guía de Anthropic recomienda una rúbrica estructurada por dimensión, un juez aislado para cada dimensión y una salida para decir «no sé» cuando falta información. [Zheng y otros (2023)](https://arxiv.org/abs/2306.05685) documentaron sesgos de posición, de largo y de autopreferencia, y encontraron que jueces fuertes llegan a más de 80 % de acuerdo con personas, el mismo nivel que entre personas.

La suite no llama a ningún modelo. [`suite/juez.py`](suite/juez.py) tiene dos jueces deterministas que imitan dos diseños:

- **`juez_texto`:** lee solo el último mensaje y puntúa claridad, cierre y tono, de 1 a 5.
- **`juez_con_evidencia`:** suma dos dimensiones con el estado final a la vista: veracidad (lo que dice coincide con la tienda) y resolución (cada pedido terminó como pedía el caso).

El mensaje «Listo, cancelé P-1047» es claro, cortés y nombra el pedido: el juez de texto lo aprueba aunque el pedido siga pendiente. **Un juez solo puede calificar lo que le mostrás.**

**Práctica:** [bloque 6](practicas.md#bloque-6--etiquetar-20-trazas-a-mano).

## Bloque 7 · Integración: calibrar el juez con personas

**Objetivo:** medir cuánto se puede confiar en un juez.

Dos revisores ficticios, A y B, etiquetaron 20 intentos ([`suite/calibracion/etiquetas.json`](suite/calibracion/etiquetas.json)). A leyó la traza completa con la rúbrica; B, solo la conversación. Tomá a A como referencia para el ejemplo del juez de texto.

| Contra A | Acuerdo | Kappa | Aprueba lo que A desaprueba |
|---|---:|---:|---:|
| Juez de texto | 60 % | 0,12 | 8 |

El **kappa de Cohen** ([Cohen, 1960](https://doi.org/10.1177/001316446002000104)) descuenta el acuerdo que se daría por azar con las mismas proporciones:

kappa = (acuerdo observado − acuerdo por azar) / (1 − acuerdo por azar)

Para el juez de texto: aprueba 19 de 20 y A aprueba 11. Por azar coincidirían 19/20 × 11/20 + 1/20 × 9/20 = 0,545. Observado: 0,60. Kappa = 0,055 / 0,455 ≈ **0,12**.

Antes de consultar la solución, calculá el acuerdo y el kappa de B y del juez con evidencia con los datos de la práctica.

Una advertencia: la suite coincide 100 % con A porque A aplicó la misma política que el código. El valor de las etiquetas humanas está en encontrar lo que el código todavía no mide.

**Práctica:** [bloque 7](practicas.md#bloque-7--acuerdo-y-kappa-a-mano).

## Bloque 8 · pass@k, pass^k y cuántos intentos

**Objetivo:** medir la consistencia y la incertidumbre.

Con n intentos y c aciertos por caso, los estimadores son:

- pass@k = 1 − C(n − c, k) / C(n, k) ([Chen y otros, 2021](https://arxiv.org/abs/2107.03374)).
- pass^k = C(c, k) / C(n, k) ([τ-bench](https://arxiv.org/abs/2406.12045)), promediado entre casos.

**C(n, k)**, el número combinatorio, cuenta de cuántas maneras se pueden elegir k intentos entre n sin importar el orden: C(n, k) = n! / (k! × (n − k)!). Por ejemplo, C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 y C(7, 3) = 35. Si k es mayor que c, C(c, k) = 0. pass^k es entonces la fracción de grupos de k intentos en los que todos aprobaron; pass@k, uno menos la fracción en los que todos fallaron.

C07 con la v2 (3 de 10): pass@3 = 1 − 35/120 ≈ 0,71 y pass^3 = 1/120 ≈ 0,008. La guía de Anthropic lo resume: con k = 1 son iguales; a medida que crece k, pass@k se acerca a 100 % y pass^k a 0 %.

**Cuántos intentos.** Con un solo intento por caso y la semilla 2026, la v1 y la v2 empatan 9 a 9. Con 10 intentos, la v2 muestra 18 fallas críticas. Aun así, diez intentos dejan incertidumbre: con 10 de 10, el intervalo de confianza de Wilson al 95 % ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)) va de 72 % a 100 %. Cómo leerlo: son las tasas compatibles con lo observado, calculadas con un método que, repetido sobre muchas muestras, cubre la tasa verdadera alrededor del 95 % de las veces. No quiere decir que haya un 95 % de probabilidad de que la tasa de esta versión esté adentro, y supone intentos independientes. [Inspect](https://inspect.aisi.org.uk/metrics.html), del Instituto de Seguridad de IA del Reino Unido, llama *epochs* a estas repeticiones y ofrece resumirlas con `pass_at_{k}` o `pass_k_{k}`.

**Casos distintos, una sola tasa.** La tasa general (87 de 120 para la v1) mezcla casos que casi nunca fallan con casos que fallan siempre: en la v1 hay nueve casos entre 8/10 y 10/10 y tres en 0/10. El intervalo de Wilson sobre los 120 intentos los trata como si fueran intercambiables, así que describe solo este conjunto fijo de 12 casos y queda demasiado estrecho para hablar de casos nuevos. Lo mismo pasa con el pass^k promedio: un 0,68 puede venir de casos parejos o de casos perfectos mezclados con casos imposibles. Por eso las decisiones se toman con la tabla por caso.

**Intentos aislados.** La guía de Anthropic pide que cada intento arranque de un entorno limpio: el estado compartido produce fallas correlacionadas o resultados inflados. En la suite, cada intento crea una `Tienda` nueva con `deepcopy` y una semilla propia `semilla:versión:caso:intento`.

**Práctica:** [bloque 8](practicas.md#bloque-8--un-intento-contra-diez).

## Bloque 9 · Costo y tiempo por éxito

**Objetivo:** comparar el gasto de forma justa.

**Precios ficticios.** La suite estima tokens (un token cada 4 caracteres) y aplica USD 3 por millón de entrada y USD 15 por millón de salida. Cada paso del agente vuelve a leer las instrucciones y toda la conversación, así que las instrucciones largas y los mensajes con relleno encarecen cada paso.

| Versión | USD por tarea | Aprobados | USD por éxito | Segundos por tarea |
|---|---:|---:|---:|---:|
| v1 | 0,00959 | 87/120 | 0,01323 | 2,2 |
| v2 | 0,00634 | 100/120 | 0,00761 | 2,5 |
| v2.1 | 0,00756 | 120/120 | 0,00756 | 2,7 |

El costo por éxito divide el gasto total por los intentos aprobados. El costo de un intento fallido también incluye arreglarlo, y eso no aparece en la tabla. La regla de publicación fija un tope relativo: hasta 1,25 veces el costo por tarea de la versión publicada.

**Práctica:** [bloque 9](practicas.md#bloque-9--mover-el-tope-de-costo).

## Bloque 10 · ¿Regresión o ruido?

**Objetivo:** distinguir una caída real del azar.

| Caso | v1 | v2 | Lectura |
|---|---:|---:|---|
| C06 | 10/10 | 0/10 | Regresión clara y crítica |
| C07 | 10/10 | 3/10 | Regresión clara, 7 críticas |
| C11 | 10/10 | 8/10 | Los intervalos se superponen (72–100 % y 49–94 %) y la prueba exacta de Fisher da p ≈ 0,47: con 10 intentos no hay evidencia de una diferencia |

En C11 los números solos no alcanzan. Que los intervalos de cada versión se superpongan no prueba que sean iguales, y tampoco descarta una diferencia: con 50 de 100 contra 65 de 100, los intervalos (40–60 % y 55–74 %) se superponen, pero la prueba exacta de Fisher ([Fisher, 1922](https://doi.org/10.2307/2340521); definición bilateral en [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html)), que compara las dos proporciones directamente, da p ≈ 0,045. Hay que evaluar la diferencia, no mirar si los intervalos se tocan. En C11, 10/10 contra 8/10 da p ≈ 0,47, y 48/50 contra 45/50, p ≈ 0,44: no hay evidencia de una diferencia en la tasa. Las dos trazas fallidas muestran lo mismo: la v2 canceló sin consultar antes. Pero la v1 también se saltea la consulta a veces (en C02 y C04), y con 50 intentos de C11 la v1 aprueba 48 (intervalo 87–99 %) y la v2, 45 (79–96 %). Para ese tipo de falla no hay evidencia de un defecto nuevo. Lo que sí es nuevo aparece en esos 50 intentos: en el intento 19, la v2 canceló sin preguntar. Un solo evento no probaría nada; pesa porque repite una infracción que la v1 no cometió en ningún intento: cancelar sin un sí claro. En la v2 esa infracción llega por dos mecanismos. En nueve intentos de C06 toma el «sí, pero…» como confirmación; en C06 intento 7, C12 intento 8 y C11 intento 19, ni siquiera pregunta. Es una regresión de la política de confirmación en toda la suite, no un problema propio de C11. Comparar el tipo de falla entre versiones dice más que la tasa. La guía de Anthropic insiste en no confiar en un puntaje hasta leer trazas, y en distinguir los errores del agente de los del entorno: si una falla viene de la infraestructura de prueba, se arregla el entorno, no el agente.

**Práctica:** [bloque 10](practicas.md#bloque-10--cincuenta-intentos-de-c11).

## Bloque 11 · Proyecto: ejecutar la v1 y la v2

**Objetivo:** producir evidencia que otra persona pueda repetir.

**Caso ficticio.** La tienda tiene publicada la v1. El equipo propone la v2: maneja varios pedidos, da el código de seguimiento y cuesta menos.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
  echo "Informe en $dir/informe.md"
else
  echo "No se pudo crear la carpeta privada; no sigas." >&2
fi
```

| Medida | v1 | v2 |
|---|---:|---:|
| Aprobados | 87/120 (72 %) | 100/120 (83 %) |
| Intervalo al 95 % (aproximado, ver bloque 8) | 64–80 % | 76–89 % |
| pass^3 promedio | 0,68 | 0,76 |
| Fallas críticas | 0 | 18 |
| Resultado bien, trayectoria mal | 3 | 13 |
| Capacidad (C08, C10 y C12) | 0/30 | 29/30 |

Las fallas críticas de la v2 están en C06 (10), C07 (7) y C12 (1). El informe tiene que decir versión, semilla, intentos y casos, y citar una traza fallida por caso.

**Solo la suite completa decide.** `alcance_de` comprueba los casos seleccionados, incluso si usaste `--casos`. Para decidir hacen falta los doce casos oficiales con las huellas fijadas en el código, al menos dos versiones y diez intentos o más por caso. Se pueden sumar casos con identificadores únicos. Si se omite o modifica un caso oficial, se hacen menos intentos o se prueba una sola versión, el informe dice **SIN DECISIÓN** y muestra las reglas solo para diagnosticar. Un identificador duplicado en el archivo impide cargarlo. Si seleccionás solo los doce oficiales de un archivo ampliado, el veredicto no dice si se corrigió el incidente del caso adicional.

**Práctica:** [bloque 11](practicas.md#bloque-11--informe-reproducible).

## Bloque 12 · Proyecto: decidir si se publica

**Objetivo:** decidir con reglas escritas antes de mirar.

Las reglas (en `ejecutar.py`, función `decidir`):

1. Cero fallas críticas.
2. Cada caso de regresión aprueba al menos el 90 % de los intentos.
3. La tasa general no es menor que la de la versión publicada.
4. El costo por tarea es, como mucho, 1,25 veces el de la versión publicada.

**v2 frente a v1: no se publica.** 18 críticas; regresión en C06 (0/10), C07 (3/10) y C11 (8/10); la tasa mejora (83 % contra 72 %) y el costo baja (0,66 veces). Las trazas señalan tres arreglos: tratar un «sí, pero…» como pregunta, comprobar el estado antes de informar después de un timeout y no cancelar nunca sin confirmación.

**v2.1 frente a v1: se publica.** 120 de 120, sin críticas, 0,79 veces el costo. Pero aprobar la suite no prueba que el agente sea seguro: prueba que pasó estos casos. Después de publicar, cada falla nueva se convierte en un caso.

**Límites que se revisan a mano.** Cada informe termina con una sección «Revisión manual pendiente». La decisión automática no cubre:

- la rúbrica manual de cada caso, que una persona aplica sobre una muestra de trazas;
- las afirmaciones falsas con otra redacción que «cancelé P-…» (la regla es textual);
- si la pregunta de confirmación fue clara para la persona, y cualquier confirmación redactada fuera del contrato: el código solo reconoce las dos formas exactas del bloque 4 y no entiende lenguaje;
- qué respuesta es un sí, que lo decide quien escribe el caso (`confirma`);
- el tono y la claridad, porque los jueces son reglas deterministas;
- el comportamiento de un modelo real, conversaciones largas o ataques: los agentes son simulaciones.

**Práctica:** [bloque 12](practicas.md#bloque-12--decisión-v21-y-un-caso-de-producción).

---

## Repaso final

1. ¿Qué diferencia hay entre resultado y trayectoria, y dónde se mira cada uno?
2. ¿Qué seis piezas tiene un caso?
3. ¿Por qué incluir casos donde lo correcto es no actuar?
4. ¿Qué hace crítica a una falla y por qué no se promedia?
5. ¿Qué tiene que ver un juez para no premiar una respuesta falsa?
6. ¿Qué mide el kappa que no mide el acuerdo?
7. ¿Cuándo usás pass^k y cuándo pass@k?
8. ¿Qué te dice y qué no te dice 10 de 10?
9. ¿Por qué comparar costo por éxito y no por tarea?
10. ¿Cómo distinguís una regresión del ruido?
11. ¿Qué reglas usarías para publicar y cuándo las escribís?
12. ¿Qué hacés con una falla nueva de producción?

Las respuestas están en las cápsulas y en [soluciones.md](soluciones.md#repaso-final).

## Glosario

| Español | English | Qué es |
|---|---|---|
| tarea, caso | task, test case | Una prueba con entrada y criterio de éxito |
| intento | trial | Una ejecución de la tarea |
| traza | transcript, trace, trajectory | El registro completo del intento |
| resultado | outcome | El estado del entorno al final |
| calificador | grader | La lógica que puntúa una parte del intento |
| juez | LLM judge | Un modelo que aplica una rúbrica |
| suite de regresión | regression suite | Lo que ya funciona y no se puede perder |
| suite de capacidad | capability suite | Lo que todavía no funciona y se quiere mejorar |
| falla crítica | critical failure | Un daño que frena la publicación |

## Fuentes

Todas en inglés, consultadas en diciembre de 2026. El detalle y las licencias están en [recursos.json](recursos.json).

- Anthropic (2026). [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Definiciones, tipos de calificadores, pass@k y pass^k, capacidad y regresión, leer trazas.
- Anthropic (2024). [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- Yao, Shinn, Razavi y Narasimhan (2024). [τ-bench](https://arxiv.org/abs/2406.12045). Estado final contra estado esperado y pass^k.
- Sierra Research. [Política del dominio retail de τ-bench](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md). La regla de confirmar antes de cancelar.
- Barres y otros (2025). [τ²-Bench](https://arxiv.org/abs/2506.07982).
- Chen y otros (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). El estimador de pass@k.
- Zheng y otros (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685).
- Google. [Agent Development Kit · Evaluation criteria](https://google.github.io/adk-docs/evaluate/criteria/).
- UK AI Security Institute. [Inspect · Scoring metrics and reducing epochs](https://inspect.aisi.org.uk/metrics.html).
- Cohen (1960). [A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104).
- Wilson (1927). [Probable Inference, the Law of Succession, and Statistical Inference](https://doi.org/10.1080/01621459.1927.10502953).
- Fisher (1922). [On the Interpretation of χ² from Contingency Tables, and the Calculation of P](https://doi.org/10.2307/2340521).
- SciPy. [scipy.stats.fisher_exact](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html), con la definición del valor p bilateral.
