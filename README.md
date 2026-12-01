# Práctica 5 · Programación dinámica

**Zamudio Monroy Gael Armando** · Análisis y Diseño de Algoritmos

Implementación en Python de mochila 0/1, cambio mínimo, subsecuencia común más larga (LCSq) y subcadena común más larga (LCS), cada uno con recursividad ingenua, memoización y tabulación.

El **[reporte de resultados](REPORTE.md)** incluye las recurrencias, justificación de optimalidad, complejidades, casos de prueba, mediciones y gráficas. Las figuras y datos de la corrida se incluyen en el repositorio.

También está disponible el **[reporte en PDF](REPORTE.pdf)**, listo para adjuntar a la entrega. Si se regeneran las mediciones, se debe volver a exportar el Markdown para actualizar el PDF.

## Ejecutar

Requisitos: **Python 3.10 o superior** y Matplotlib. Los algoritmos y pruebas no necesitan paquetes externos.

```bash
python -m pip install -r requirements.txt
python main.py
```

El programa primero ejecuta las pruebas. Si todas pasan, mide los algoritmos, guarda los CSV, exporta cuatro gráficas en PNG y SVG y actualiza `REPORTE.md`. Las mediciones pueden tardar más según el equipo.

```bash
python main.py --solo-pruebas
python main.py --repeticiones 9
```

También se pueden ejecutar las pruebas directamente con `python -m unittest discover -s pruebas -v`.

## Qué resuelve cada módulo

| Módulo | Entrada | Salida |
| --- | --- | --- |
| `algoritmos/mochila.py` | Pesos, valores y capacidad entera no negativa | Máximo valor; cada objeto se usa una vez. |
| `algoritmos/cambio.py` | Denominaciones positivas y monto entero no negativo | Mínimo número de monedas ilimitadas; `None` si no es posible. |
| `algoritmos/subsecuencia.py` | Dos cadenas | Longitud de su LCSq; permite saltos. |
| `algoritmos/subcadena.py` | Dos cadenas | Longitud de su LCS; exige continuidad. |

En cada módulo se llaman igual las funciones: `ingenua`, `memoizacion` y `tabulacion`. Devuelven el valor óptimo, sin reconstruir una solución concreta. Las cadenas distinguen mayúsculas y minúsculas; se comparan caracteres de Python sin normalización de Unicode.

```python
from algoritmos import mochila, cambio, subsecuencia, subcadena

print(mochila.tabulacion([10, 20, 30], [60, 100, 120], 50))  # 220
print(cambio.memoizacion([1, 3, 4], 6))                    # 2
print(subsecuencia.ingenua("ABCDEF", "ACE"))              # 3
print(subcadena.tabulacion("ABCDEF", "ACE"))              # 1
```

## Organización

| Ruta | Contenido |
| --- | --- |
| [REPORTE.md](REPORTE.md) | Documento para leer o exportar a PDF. |
| [algoritmos/](algoritmos/) | Las tres versiones por problema. |
| [pruebas/](pruebas/) | 33 casos conocidos y 400 aleatorios con oráculos independientes; validación adicional. |
| [experimentos/ejecutar.py](experimentos/ejecutar.py) | Diseño de escenarios y ejecución de mediciones. |
| [resultados/](resultados/) | Datos y entorno de ejecución. |
| [resultados/graficas/](resultados/graficas/) | Cuatro figuras, cada una en PNG y SVG. |
| [docs/reporte_base.md](docs/reporte_base.md) | Plantilla editable para regenerar el reporte. |

Las familias de rendimiento tienen respuestas conocidas por construcción y límites preventivos para las versiones exponenciales. Una versión marcada como omitida no se midió en ese tamaño. Las gráficas usan escala logarítmica en tiempo y bandas mínimo–máximo. Los detalles del método están en el reporte.
