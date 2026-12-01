import itertools
import random
import unittest
from collections import deque

from algoritmos import cambio, mochila, subcadena, subsecuencia
from pruebas.casos import CASOS

MODULOS = {
    "mochila": mochila,
    "cambio": cambio,
    "subsecuencia": subsecuencia,
    "subcadena": subcadena,
}
VERSIONES = ("ingenua", "memoizacion", "tabulacion")
SEMILLA = 20261125
CASOS_ALEATORIOS = 100


def oraculo_mochila(pesos, valores, capacidad):
    # Enumero subconjuntos; aquí no uso la recurrencia del algoritmo.
    mejor = 0
    for seleccion in itertools.product((0, 1), repeat=len(pesos)):
        if sum(p * s for p, s in zip(pesos, seleccion)) <= capacidad:
            mejor = max(mejor, sum(v * s for v, s in zip(valores, seleccion)))
    return mejor


def oraculo_cambio(monedas, monto):
    # Cada nivel de BFS equivale a agregar una moneda.
    pendientes = deque([(0, 0)])
    visitados = {0}
    while pendientes:
        actual, cantidad = pendientes.popleft()
        if actual == monto:
            return cantidad
        for moneda in monedas:
            siguiente = actual + moneda
            if siguiente <= monto and siguiente not in visitados:
                visitados.add(siguiente)
                pendientes.append((siguiente, cantidad + 1))
    return None


def oraculo_subsecuencia(a, b):
    mejor = 0
    for seleccion in itertools.product((0, 1), repeat=len(a)):
        candidata = ''.join(c for c, incluir in zip(a, seleccion) if incluir)
        recorrido = iter(b)
        if all(any(c == otro for otro in recorrido) for c in candidata):
            mejor = max(mejor, len(candidata))
    return mejor


def oraculo_subcadena(a, b):
    return max(
        (j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1)
         if a[i:j] in b), default=0
    )


class PruebasAlgoritmos(unittest.TestCase):
    def comprobar(self, problema, argumentos, esperado):
        for version in VERSIONES:
            with self.subTest(problema=problema, version=version, argumentos=argumentos):
                self.assertEqual(getattr(MODULOS[problema], version)(*argumentos), esperado)

    def test_casos_conocidos(self):
        for problema, casos in CASOS.items():
            for nombre, argumentos, esperado in casos:
                with self.subTest(caso=nombre):
                    self.comprobar(problema, argumentos, esperado)

    def test_mochila_aleatoria(self):
        rng = random.Random(SEMILLA)
        for _ in range(CASOS_ALEATORIOS):
            n = rng.randrange(9)
            args = ([rng.randrange(6) for _ in range(n)],
                    [rng.randrange(12) for _ in range(n)], rng.randrange(13))
            self.comprobar("mochila", args, oraculo_mochila(*args))

    def test_cambio_aleatorio(self):
        rng = random.Random(SEMILLA + 1)
        for _ in range(CASOS_ALEATORIOS):
            args = ([rng.randrange(1, 8) for _ in range(rng.randrange(6))], rng.randrange(13))
            self.comprobar("cambio", args, oraculo_cambio(*args))

    def test_subsecuencia_aleatoria(self):
        rng = random.Random(SEMILLA + 2)
        for _ in range(CASOS_ALEATORIOS):
            args = tuple(''.join(rng.choices("ABC", k=rng.randrange(8))) for _ in range(2))
            self.comprobar("subsecuencia", args, oraculo_subsecuencia(*args))

    def test_subcadena_aleatoria(self):
        rng = random.Random(SEMILLA + 3)
        for _ in range(CASOS_ALEATORIOS):
            args = tuple(''.join(rng.choices("ABC", k=rng.randrange(8))) for _ in range(2))
            self.comprobar("subcadena", args, oraculo_subcadena(*args))

    def test_entradas_invalidas(self):
        invalidas = {
            "mochila": [([1], [], 2), ([-1], [2], 3), ([1], [-2], 3),
                        ([1], [2], -1), ([1.5], [2], 3), ([1], [2], True)],
            "cambio": [([0, 1], 4), ([-2], 4), ([1.5], 4), ([1], -1), ([True], 2)],
            "subsecuencia": [(None, "a"), ("a", ["a"])],
            "subcadena": [(None, "a"), ("a", ["a"])],
        }
        for problema, casos in invalidas.items():
            for args in casos:
                for version in VERSIONES:
                    with self.subTest(problema=problema, version=version, args=args):
                        with self.assertRaises(ValueError):
                            getattr(MODULOS[problema], version)(*args)

    def test_no_modificar_entradas(self):
        pesos, valores, monedas = [3, 1], [4, 2], [4, 1, 3, 3]
        for version in VERSIONES:
            getattr(mochila, version)(pesos, valores, 3)
            getattr(cambio, version)(monedas, 6)
        self.assertEqual((pesos, valores, monedas), ([3, 1], [4, 2], [4, 1, 3, 3]))

    def test_cache_independiente(self):
        self.assertEqual(mochila.memoizacion([1], [7], 1), 7)
        self.assertEqual(mochila.memoizacion([1], [2], 1), 2)
        self.assertEqual(cambio.memoizacion([1], 3), 3)
        self.assertIsNone(cambio.memoizacion([2], 3))
        self.assertEqual(subsecuencia.memoizacion("AA", "AA"), 2)
        self.assertEqual(subsecuencia.memoizacion("AA", "BB"), 0)
        self.assertEqual(subcadena.memoizacion("AA", "AA"), 2)
        self.assertEqual(subcadena.memoizacion("AA", "BB"), 0)


if __name__ == "__main__":
    unittest.main()

