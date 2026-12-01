"""LCSq: longitud de la subsecuencia común más larga (permite saltos)."""

from functools import lru_cache

from .validacion import cadenas


def ingenua(a, b):
    cadenas(a, b)

    def resolver(i, j):
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return 1 + resolver(i - 1, j - 1)
        return max(resolver(i - 1, j), resolver(i, j - 1))

    return resolver(len(a), len(b))


def memoizacion(a, b):
    cadenas(a, b)

    @lru_cache(maxsize=None)
    def resolver(i, j):
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return 1 + resolver(i - 1, j - 1)
        return max(resolver(i - 1, j), resolver(i, j - 1))

    return resolver(len(a), len(b))


def tabulacion(a, b):
    cadenas(a, b)
    tabla = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                tabla[i][j] = 1 + tabla[i - 1][j - 1]
            else:
                tabla[i][j] = max(tabla[i - 1][j], tabla[i][j - 1])
    return tabla[-1][-1]

