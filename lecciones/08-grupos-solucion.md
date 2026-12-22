# Qué queda oculto cuando alcanza con uno

En C11 dos fallas no alcanzan para formar un trío. Por eso `pass@3` vale 1. Hay 8 × 7 × 6 / 6 = 56 tríos sin fallas: `pass^3` vale 56/120, cerca del 47 %. Los otros 64 tríos combinan aciertos y fallas. El primer criterio los acepta; el segundo los rechaza.

Entre seis intentos hay 15 grupos de cuatro: elegir los dos que quedan afuera da 6 × 5 / 2 posibilidades. Para los parches, `pass@4` vale 1: una sola falla no puede ocupar cuatro lugares. En atención, `pass^4` vale C(5, 4)/15 = 5/15, un tercio. Solo sirven los grupos que dejan afuera la falla.

Ambas cuentas requieren al menos cuatro intentos distintos. Con cuatro habría un único grupo, muy poca evidencia. Si las pruebas pueden aceptar un parche malo, que exista uno bueno no garantiza que lo elijan. Habría que evaluar también el parche seleccionado con una comprobación independiente.
