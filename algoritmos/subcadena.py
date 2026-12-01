"""LCS: longitud de la subcadena común más larga (sin saltos)."""

from functools import lru_cache

from .validacion import cadenas


def ingenua(a, b):
    cadenas(a, b)

    def sufijo(i, j):
        if i == 0 or j == 0 or a[i - 1] != b[j - 1]:
            return 0
        return 1 + sufijo(i - 1, j - 1)

    # La mejor coincidencia puede terminar en cualquier pareja de posiciones.
    return max(
        (sufijo(i, j) for i in range(1, len(a) + 1) for j in range(1, len(b) + 1)),
        default=0,
    )


def memoizacion(a, b):
    cadenas(a, b)

    @lru_cache(maxsize=None)
    def sufijo(i, j):
        if i == 0 or j == 0 or a[i - 1] != b[j - 1]:
            return 0
        return 1 + sufijo(i - 1, j - 1)

    return max(
        (sufijo(i, j) for i in range(1, len(a) + 1) for j in range(1, len(b) + 1)),
        default=0,
    )


def tabulacion(a, b):
    cadenas(a, b)
    tabla = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    mejor = 0
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                tabla[i][j] = 1 + tabla[i - 1][j - 1]
                mejor = max(mejor, tabla[i][j])
            # Si no coinciden queda cero: la continuidad se rompió.
    return mejor

