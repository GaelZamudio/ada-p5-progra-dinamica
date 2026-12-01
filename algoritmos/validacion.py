"""Validaciones compartidas; se ejecutan una sola vez por solución."""


def entero_no_negativo(valor: int, nombre: str) -> None:
    if type(valor) is not int or valor < 0:
        raise ValueError(f"{nombre} debe ser un entero no negativo")


def mochila(pesos, valores, capacidad):
    entero_no_negativo(capacidad, "capacidad")
    pesos, valores = tuple(pesos), tuple(valores)
    if len(pesos) != len(valores):
        raise ValueError("Debe haber un valor por cada peso")
    for peso in pesos:
        entero_no_negativo(peso, "peso")
    for valor in valores:
        entero_no_negativo(valor, "valor")
    return pesos, valores


def cambio(monedas, monto):
    entero_no_negativo(monto, "monto")
    monedas = tuple(monedas)
    for moneda in monedas:
        if type(moneda) is not int or moneda <= 0:
            raise ValueError("Las denominaciones deben ser enteros positivos")
    return tuple(sorted(set(monedas)))


def cadenas(a, b):
    if not isinstance(a, str) or not isinstance(b, str):
        raise ValueError("Las entradas deben ser cadenas")

