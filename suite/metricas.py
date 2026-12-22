"""Cuentas de la suite, con la biblioteca estándar."""

from math import comb, sqrt


def pass_at_k(n, c, k):
    """Probabilidad de que al menos uno de k intentos salga bien (estimador de Chen et al., 2021)."""
    if k > n:
        raise ValueError("k no puede ser mayor que n")
    return 1 - comb(n - c, k) / comb(n, k)


def pass_hat_k(n, c, k):
    """Probabilidad de que los k intentos salgan bien (pass^k, Yao et al., 2024)."""
    if k > n:
        raise ValueError("k no puede ser mayor que n")
    return comb(c, k) / comb(n, k)


def wilson(c, n, z=1.96):
    """Intervalo de Wilson al 95 % para una proporción c/n."""
    if n == 0:
        return (0.0, 1.0)
    p = c / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    radio = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (max(0.0, centro - radio), min(1.0, centro + radio))


def fisher_exacto(c1, n1, c2, n2):
    """Valor p bilateral de la prueba exacta de Fisher para c1/n1 contra c2/n2.

    Compara la diferencia entre las dos proporciones directamente. Que los intervalos
    individuales se superpongan no la descarta: 50/100 contra 65/100 se superponen y
    p ≈ 0,045.
    """
    total = c1 + c2
    def prob(x):
        return comb(n1, x) * comb(n2, total - x) / comb(n1 + n2, total)
    observada = prob(c1)
    return min(1.0, sum(prob(x) for x in range(max(0, total - n2), min(total, n1) + 1)
                        if prob(x) <= observada * (1 + 1e-7)))


def kappa(a, b):
    """Kappa de Cohen entre dos listas de etiquetas de igual largo."""
    if len(a) != len(b) or not a:
        raise ValueError("hacen falta dos listas no vacías del mismo largo")
    n = len(a)
    observado = sum(x == y for x, y in zip(a, b)) / n
    etiquetas = set(a) | set(b)
    esperado = sum((a.count(e) / n) * (b.count(e) / n) for e in etiquetas)
    if esperado == 1:
        return 1.0
    return (observado - esperado) / (1 - esperado)


def acuerdo(a, b):
    return sum(x == y for x, y in zip(a, b)) / len(a)
