"""Mediciones reproducibles: entradas deterministas, cachés nuevas y datos crudos."""

import csv
import gc
import hashlib
import json
import os
import platform
import statistics
import sys
from datetime import datetime, timezone
from time import perf_counter_ns

from algoritmos import cambio, mochila, subcadena, subsecuencia
from pruebas.casos import CASOS
from pruebas.test_algoritmos import CASOS_ALEATORIOS, SEMILLA

MODULOS = {"mochila": mochila, "cambio": cambio, "subsecuencia": subsecuencia, "subcadena": subcadena}
VERSIONES = ("ingenua", "memoizacion", "tabulacion")
NOMBRES = {"mochila": "Mochila 0/1", "cambio": "Cambio mínimo", "subsecuencia": "Subsecuencia común (LCSq)", "subcadena": "Subcadena común (LCS)"}
ETIQUETAS = {"ingenua": "Ingenua", "memoizacion": "Memoización", "tabulacion": "Tabulación"}


def crear_escenarios():
    escenarios = []

    def agregar(problema, familia, tamano, args, esperado, limite):
        escenarios.append({"problema": problema, "familia": familia, "tamano": tamano,
                           "argumentos": args, "esperado": esperado, "limite_ingenua": limite})

    for n in (6, 10, 14, 18, 30, 60, 120):
        agregar("mochila", "capacidad_media", n, ([1] * n, [1] * n, n // 2), n // 2, 18)
        agregar("mochila", "capacidad_cero", n, ([1] * n, [1] * n, 0), 0, 120)
    for monto in (6, 12, 18, 24, 60, 120, 240):
        agregar("cambio", "varias_monedas", monto, ([1, 3, 4], monto), (monto + 3) // 4, 24)
        agregar("cambio", "una_moneda", monto, ([1], monto), monto, 240)
    for n in (3, 5, 7, 9, 30, 60, 120):
        agregar("subsecuencia", "sin_coincidencias", n, ("A" * n, "B" * n), 0, 9)
        agregar("subsecuencia", "identicas", n, ("A" * n, "A" * n), n, 120)
    for n in (8, 16, 32, 64, 128):
        agregar("subcadena", "repetidas", n, ("A" * n, "A" * n), n, 128)
        agregar("subcadena", "sin_coincidencias", n, ("A" * n, "B" * n), 0, 128)
    return escenarios


def medir(funcion, argumentos, esperado, repeticiones):
    inicio = perf_counter_ns()
    resultado = funcion(*argumentos)
    calentamiento_ns = max(1, perf_counter_ns() - inicio)
    if resultado != esperado:
        raise AssertionError(f"Resultado incorrecto en {funcion.__module__}.{funcion.__name__}")
    # Las llamadas muy cortas se agrupan para reducir el peso del reloj y el bucle.
    iteraciones = max(1, min(32, 2_000_000 // calentamiento_ns))
    muestras = []
    for _ in range(repeticiones):
        gc.collect()
        gc_activo = gc.isenabled()
        gc.disable()
        try:
            inicio = perf_counter_ns()
            for _ in range(iteraciones):
                resultado = funcion(*argumentos)
            duracion = perf_counter_ns() - inicio
        finally:
            if gc_activo:
                gc.enable()
        if resultado != esperado:
            raise AssertionError("La solución cambió durante la medición")
        muestras.append(duracion / iteraciones / 1_000_000)
    gc.collect()
    return iteraciones, muestras


def graficar(filas, carpeta):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    colores = {"ingenua": "#c44838", "memoizacion": "#17648f", "tabulacion": "#218467"}
    for problema in MODULOS:
        seleccion = [f for f in filas if f["problema"] == problema]
        familias = list(dict.fromkeys(f["familia"] for f in seleccion))
        fig, ejes = plt.subplots(1, len(familias), figsize=(11, 4.4), layout="constrained")
        fig.suptitle(NOMBRES[problema] + " · tiempos medidos", fontsize=15, fontweight="bold")
        for eje, familia in zip(ejes, familias):
            for version in VERSIONES:
                datos = [f for f in seleccion if f["familia"] == familia
                         and f["version"] == version and f["estado"] == "medido"]
                x = [f["tamano"] for f in datos]
                y = [f["mediana_ms"] for f in datos]
                eje.plot(x, y, marker="o", markersize=4, color=colores[version], label=ETIQUETAS[version])
                eje.fill_between(x, [f["min_ms"] for f in datos], [f["max_ms"] for f in datos],
                                 color=colores[version], alpha=0.13)
            eje.set_title(familia.replace("_", " ").capitalize())
            eje.set_xlabel("Monto" if problema == "cambio" else "Objetos (n)" if problema == "mochila" else "Longitud de cada cadena (n = m)")
            eje.set_ylabel("Milisegundos por llamada · escala log")
            eje.set_yscale("log")
            eje.grid(True, which="both", alpha=0.18)
            eje.legend(fontsize=8)
        fig.savefig(carpeta / f"{problema}.png", dpi=180)
        fig.savefig(carpeta / f"{problema}.svg")
        plt.close(fig)
    return matplotlib.__version__


def tabla_casos():
    lineas = ["| Problema | Caso | Entrada | Resultado óptimo |",
              "| --- | --- | --- | ---: |"]
    for problema, casos in CASOS.items():
        for nombre, args, esperado in casos:
            valor = "Sin solución (`None`)" if esperado is None else str(esperado)
            lineas.append(f"| {NOMBRES[problema]} | {nombre} | `{args!r}` | {valor} |")
    return '\n'.join(lineas)


def tablas_tiempos(filas):
    secciones = []
    for problema in MODULOS:
        secciones.extend([f"### {NOMBRES[problema]}", "",
                          f"![Tiempos de {NOMBRES[problema]}](resultados/graficas/{problema}.png)", "",
                          "| Familia | Tamaño | Ingenua (ms) | Memoización (ms) | Tabulación (ms) |",
                          "| --- | ---: | ---: | ---: | ---: |"])
        claves = dict.fromkeys((f["familia"], f["tamano"]) for f in filas if f["problema"] == problema)
        for familia, tamano in claves:
            valores = []
            for version in VERSIONES:
                fila = next(f for f in filas if (f["problema"], f["familia"], f["tamano"], f["version"])
                            == (problema, familia, tamano, version))
                valores.append(f'{fila["mediana_ms"]:.6f}' if fila["estado"] == "medido" else "Omitida")
            secciones.append(f"| {familia} | {tamano} | " + " | ".join(valores) + " |")
        secciones.append("")
    return '\n'.join(secciones)


def observaciones(filas):
    lineas = []
    for problema, familia, tamano in (("mochila", "capacidad_media", 18), ("cambio", "varias_monedas", 24),
                                      ("subsecuencia", "sin_coincidencias", 9), ("subcadena", "repetidas", 128)):
        datos = {f["version"]: f["mediana_ms"] for f in filas if f["problema"] == problema
                 and f["familia"] == familia and f["tamano"] == tamano}
        cociente = datos["ingenua"] / datos["tabulacion"]
        lineas.append(f'- **{NOMBRES[problema]}, {familia}, tamaño {tamano}:** la mediana ingenua fue '
                      f'{datos["ingenua"]:.6f} ms y la de tabulación {datos["tabulacion"]:.6f} ms. '
                      f'El cociente ingenua/tabulación fue **{cociente:.2f}×** en esta ejecución.')
    return '\n'.join(lineas)


def ejecutar(raiz, repeticiones, pruebas_ejecutadas):
    salida = raiz / "resultados"
    graficas = salida / "graficas"
    graficas.mkdir(parents=True, exist_ok=True)
    escenarios = crear_escenarios()
    (salida / "escenarios.json").write_text(json.dumps(escenarios, indent=2, ensure_ascii=False) + '\n', encoding="utf-8")
    filas, crudas = [], []
    for escenario in escenarios:
        problema, familia, tamano = (escenario[k] for k in ("problema", "familia", "tamano"))
        print(f"Midiendo {problema}: {familia}, tamaño {tamano}", flush=True)
        for version in VERSIONES:
            fila = {k: escenario[k] for k in ("problema", "familia", "tamano")}
            fila.update(version=version, esperado=escenario["esperado"], estado="medido",
                        iteraciones="", repeticiones="", mediana_ms="", min_ms="", max_ms="")
            if version == "ingenua" and tamano > escenario["limite_ingenua"]:
                fila["estado"] = "omitido_por_limite_predefinido"
            else:
                iteraciones, muestras = medir(getattr(MODULOS[problema], version), escenario["argumentos"],
                                             escenario["esperado"], repeticiones)
                fila.update(iteraciones=iteraciones, repeticiones=repeticiones, mediana_ms=statistics.median(muestras),
                            min_ms=min(muestras), max_ms=max(muestras))
                for numero, valor in enumerate(muestras, start=1):
                    crudas.append(dict(problema=problema, familia=familia, tamano=tamano, version=version,
                                       muestra=numero, iteraciones=iteraciones, ms_por_llamada=valor))
            filas.append(fila)
    for nombre, datos in (("tiempos.csv", filas), ("muestras.csv", crudas)):
        with (salida / nombre).open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=list(datos[0]))
            escritor.writeheader()
            escritor.writerows(datos)

    version_matplotlib = graficar(filas, graficas)
    archivos_codigo = sorted(p for p in raiz.rglob("*.py") if ".venv" not in p.parts)
    hashes = {p.relative_to(raiz).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in archivos_codigo}
    metadata = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version, "sistema": platform.platform(), "procesador": platform.processor(),
        "procesadores_logicos": os.cpu_count(), "matplotlib": version_matplotlib,
        "reloj": "perf_counter_ns", "repeticiones": repeticiones,
        "semilla_pruebas": SEMILLA, "casos_aleatorios_por_problema": CASOS_ALEATORIOS,
        "metodos_unittest": pruebas_ejecutadas, "casos_conocidos": sum(map(len, CASOS.values())),
        "mediciones": sum(f["estado"] == "medido" for f in filas),
        "omitidas": sum(f["estado"] != "medido" for f in filas),
        "gc_durante_medicion": "desactivado; recolección entre muestras",
        "cache": "nueva en cada llamada, incluido el calentamiento",
        "sha256_codigo": hashes,
    }
    (salida / "entorno.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n', encoding="utf-8")
    entorno = '\n'.join([
        f'- Fecha de la ejecución (UTC): `{metadata["fecha_utc"]}`.',
        f'- Python: `{platform.python_version()}`; Matplotlib: `{version_matplotlib}`.',
        f'- Sistema: `{metadata["sistema"]}`.',
        f'- Procesador reportado por Python: `{metadata["procesador"]}`; procesadores lógicos: {metadata["procesadores_logicos"]}.',
        f'- Pruebas: {pruebas_ejecutadas} métodos de `unittest`, {metadata["casos_conocidos"]} casos conocidos '
        f'y {4 * CASOS_ALEATORIOS} aleatorios, cada uno comprobado en las tres versiones.',
        f'- Mediciones completadas: {metadata["mediciones"]}; combinaciones omitidas por límites previos: {metadata["omitidas"]}.',
        f'- Muestras por medición: {repeticiones}.',
    ])
    plantilla = (raiz / "docs" / "reporte_base.md").read_text(encoding="utf-8")
    for marcador, valor in {"{{ENTORNO}}": entorno, "{{CASOS}}": tabla_casos(),
                            "{{TIEMPOS}}": tablas_tiempos(filas), "{{OBSERVACIONES}}": observaciones(filas)}.items():
        plantilla = plantilla.replace(marcador, valor)
    (raiz / "REPORTE.md").write_text(plantilla, encoding="utf-8")
    print(f"Listo: {salida} y {raiz / 'REPORTE.md'}", flush=True)
