En C11, la v1 aprueba 10 de 10 intentos y la v2, 8 de 10. ¿La v2 empeoró o tuvo mala suerte?

## Los números solos {ejemplo}

Los intervalos son de 72 % a 100 % para la v1 y de 49 % a 94 % para la v2. Que se superpongan no prueba igualdad ni descarta una diferencia: hay que evaluar la diferencia misma. La prueba exacta de Fisher da p ≈ 0,47: con diez intentos no hay evidencia de que la v2 empeorara.

En C06 no hay duda: 10 de 10 contra 0 de 10. En C07 tampoco: 10 de 10 contra 3 de 10, con siete fallas críticas.

## La traza decide

Las dos fallas de C11 son iguales: la v2 canceló sin consultar el pedido. No es nuevo: la v1 también saltea la consulta, en C02 y C04. Con 50 intentos de C11, la v1 aprueba 48 y la v2, 45. ==Una caída chica se confirma comparando el tipo de falla en las dos versiones==, no sumando decimales.

Lo nuevo aparece en esos 50 intentos: en el intento 19, la v2 canceló sin preguntar. Aislado no probaría nada, pero la v1 nunca canceló sin un sí claro. Con 10 intentos, la v2 ya lo hacía por dos vías: sin preguntar (C06 intento 7, C12 intento 8) o tomando un «sí, pero…» como sí (los otros nueve de C06).

## Para llevarte {llevarte}

Ante una caída, mirá el intervalo y leé las trazas fallidas antes de decidir si es una regresión.
