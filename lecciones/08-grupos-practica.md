# Con guía: cancelar con el motivo correcto

**Para qué sirve.** Vas a calcular las dos medidas y a decidir cuál le importa a cada producto.

**Qué buscás:** pass@3 y pass^3 de este caso.

**Con qué datos:** una persona pide cancelar algo que compró por error. El agente tiene que cancelarlo con ese motivo. La versión nueva (`v2`) lo hace bien en 8 de 10 intentos. En los archivos es el caso `C11`.

**Un ejemplo resuelto.** En el timeout de Ana había 3 buenos y 7 malos. Tríos con todo mal: 7 × 6 × 5 / 6 = 35. pass@3 = 85/120. Tríos con todo bien: 1. pass^3 = 1/120.

1. Dibujá diez casillas y marcá dos fallas. ¿Cuántos tríos podés armar solo con fallas? Con eso, ¿cuánto da pass@3?
2. ¿Cuántos tríos tienen todo bien? Empezá con 8 × 7 × 6 y dividí por 6. ¿Cuánto da pass^3?
3. ¿Qué tienen adentro los tríos que cuentan para una medida y no para la otra?

**Cómo sabés si salió bien:** los tríos con todo bien, con todo mal y mezclados suman 120.

## Sin ayuda: dos productos

**Qué buscás:** elegir y calcular la medida que corresponde a cada uno.

**Con qué datos:** en cada producto probamos un caso seis veces, y salió bien cinco.

- **Producto 1:** una herramienta escribe cuatro arreglos para un programa. Unas pruebas eligen uno que funcione, si existe. Esas pruebas nunca se equivocan.
- **Producto 2:** un agente contesta cuatro consultas de personas distintas. Las respuestas salen directo, sin que nadie las revise.

1. ¿Qué medida usás para cada producto, y con qué k? ¿Cuánto da?
2. ¿Cuántos intentos por caso hacen falta, como mínimo, para poder calcularla?
3. ¿Qué cambia en el producto 1 si las pruebas a veces aceptan un arreglo malo?

**Cómo sabés si salió bien:** podés decir, para cada producto, quién descarta una respuesta mala antes de que haga daño.
