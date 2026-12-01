"""Ejecuta pruebas y después genera los resultados de la práctica."""

import argparse
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solo-pruebas", action="store_true", help="No medir ni generar gráficas")
    parser.add_argument("--repeticiones", type=int, default=5, help="Muestras por medición (mínimo 3)")
    args = parser.parse_args()
    if args.repeticiones < 3:
        parser.error("Se necesitan al menos 3 repeticiones")

    suite = unittest.defaultTestLoader.discover(str(RAIZ / "pruebas"), top_level_dir=str(RAIZ))
    resultado = unittest.TextTestRunner(verbosity=2).run(suite)
    if not resultado.wasSuccessful():
        return 1
    if not args.solo_pruebas:
        from experimentos.ejecutar import ejecutar
        ejecutar(RAIZ, args.repeticiones, resultado.testsRun)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
