"""Mochila 0/1: cada objeto se puede tomar como máximo una vez."""

from functools import lru_cache

from . import validacion


def ingenua(pesos, valores, capacidad):
    pesos, valores = validacion.mochila(pesos, valores, capacidad)

    def resolver(i, espacio):
        # Aunque el espacio sea cero, todavía puede haber objetos de peso cero.
        if i == len(pesos):
            return 0
        mejor = resolver(i + 1, espacio)
        if pesos[i] <= espacio:
            mejor = max(mejor, valores[i] + resolver(i + 1, espacio - pesos[i]))
        return mejor

    return resolver(0, capacidad)


def memoizacion(pesos, valores, capacidad):
    pesos, valores = validacion.mochila(pesos, valores, capacidad)

    @lru_cache(maxsize=None)
    def resolver(i, espacio):
        if i == len(pesos):
            return 0
        mejor = resolver(i + 1, espacio)
        if pesos[i] <= espacio:
            mejor = max(mejor, valores[i] + resolver(i + 1, espacio - pesos[i]))
        return mejor

    return resolver(0, capacidad)


def tabulacion(pesos, valores, capacidad):
    pesos, valores = validacion.mochila(pesos, valores, capacidad)
    tabla = [[0] * (capacidad + 1) for _ in range(len(pesos) + 1)]
    for i, (peso, valor) in enumerate(zip(pesos, valores), start=1):
        for espacio in range(capacidad + 1):
            tabla[i][espacio] = tabla[i - 1][espacio]
            if peso <= espacio:
                tabla[i][espacio] = max(
                    tabla[i][espacio], valor + tabla[i - 1][espacio - peso]
                )
    return tabla[-1][capacidad]

