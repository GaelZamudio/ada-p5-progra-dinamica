"""Cambio exacto con el mínimo de monedas; None significa que no existe solución."""

from functools import lru_cache
from math import inf

from . import validacion


def ingenua(monedas, monto):
    monedas = validacion.cambio(monedas, monto)

    def resolver(restante):
        if restante == 0:
            return 0
        mejor = inf
        for moneda in monedas:
            if moneda > restante:
                break
            mejor = min(mejor, 1 + resolver(restante - moneda))
        return mejor

    resultado = resolver(monto)
    return None if resultado == inf else resultado


def memoizacion(monedas, monto):
    monedas = validacion.cambio(monedas, monto)

    @lru_cache(maxsize=None)
    def resolver(restante):
        if restante == 0:
            return 0
        mejor = inf
        for moneda in monedas:
            if moneda > restante:
                break
            mejor = min(mejor, 1 + resolver(restante - moneda))
        return mejor

    resultado = resolver(monto)
    return None if resultado == inf else resultado


def tabulacion(monedas, monto):
    monedas = validacion.cambio(monedas, monto)
    tabla = [0] + [inf] * monto
    for restante in range(1, monto + 1):
        for moneda in monedas:
            if moneda > restante:
                break
            tabla[restante] = min(tabla[restante], 1 + tabla[restante - moneda])
    return None if tabla[monto] == inf else tabla[monto]

