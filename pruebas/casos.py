"""Casos pequeños con respuestas conocidas para las cuatro soluciones."""

CASOS = {
    "mochila": [
        ("clásico", ([10, 20, 30], [60, 100, 120], 50), 220),
        ("sin objetos", ([], [], 10), 0),
        ("sin capacidad", ([1, 2], [8, 9], 0), 0),
        ("ninguno cabe", ([5, 7], [10, 20], 3), 0),
        ("todos caben", ([2, 3, 4], [3, 4, 5], 9), 12),
        ("objeto de peso cero", ([0, 2], [5, 3], 0), 5),
        ("empate", ([2, 2], [3, 3], 2), 3),
        ("no reutilizar objetos", ([2], [3], 4), 3),
    ],
    "cambio": [
        ("sistema usual", ([1, 5, 10], 18), 5),
        ("contraejemplo voraz", ([1, 3, 4], 6), 2),
        ("imposible", ([4, 6], 7), None),
        ("monto cero", ([2, 5], 0), 0),
        ("sin monedas", ([], 7), None),
        ("sin monedas y monto cero", ([], 0), 0),
        ("duplicadas y desordenadas", ([4, 1, 3, 3], 6), 2),
        ("reutilizar denominación", ([3], 9), 3),
    ],
    "subsecuencia": [
        ("clásico", ("ABCBDAB", "BDCABA"), 4),
        ("una vacía", ("", "ABC"), 0),
        ("ambas vacías", ("", ""), 0),
        ("idénticas", ("BANANA", "BANANA"), 6),
        ("sin coincidencias", ("ABC", "XYZ"), 0),
        ("con saltos", ("ABCDEF", "ACE"), 3),
        ("repetidos", ("AAAA", "AA"), 2),
        ("Unicode", ("niño", "año"), 2),
    ],
    "subcadena": [
        ("coincidencia interior", ("ABABC", "BABCA"), 4),
        ("una vacía", ("", "ABC"), 0),
        ("ambas vacías", ("", ""), 0),
        ("idénticas", ("BANANA", "BANANA"), 6),
        ("sin coincidencias", ("ABC", "XYZ"), 0),
        ("no permite saltos", ("ABCDEF", "ACE"), 1),
        ("repetidos", ("AAAA", "AA"), 2),
        ("no termina al final", ("XYZab", "XYZcd"), 3),
        ("Unicode", ("niño", "año"), 2),
    ],
}

