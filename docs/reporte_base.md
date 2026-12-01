# Práctica 5: Programación dinámica

**Alumno:** Zamudio Monroy Gael Armando  
**Materia:** Análisis y Diseño de Algoritmos  
**Lenguaje:** Python 3

## 1. Objetivo

Implementar y comparar recursividad ingenua, memoización y tabulación para mochila, cambio, subsecuencia común más larga y subcadena común más larga. La comparación considera dos aspectos: que el resultado sea óptimo y cuánto trabajo requiere obtenerlo.

Las versiones se evalúan sobre el mismo problema y la misma entrada. Una solución más rápida no se considera mejor si cambia el resultado esperado.

## 2. Alcance y decisiones

- **Mochila 0/1:** cada objeto puede elegirse una sola vez. Los pesos, valores y la capacidad son enteros no negativos. Se devuelve el valor máximo sin exceder la capacidad; no es obligatorio llenarla.
- **Cambio mínimo:** se busca formar un monto exacto con el menor número de monedas. Hay disponibilidad ilimitada de cada denominación positiva. Se devuelve `None` cuando es imposible. No se cuenta el número de maneras de dar cambio.
- **LCSq:** se devuelve la longitud de la subsecuencia común más larga; se permite saltar caracteres conservando su orden.
- **LCS:** se devuelve la longitud de la subcadena común más larga; los caracteres deben ser consecutivos en ambas cadenas.

Las funciones calculan el valor o longitud óptimos. No reconstruyen la selección de objetos, la combinación de monedas ni la cadena correspondiente. Los ejemplos de soluciones que aparecen abajo son comprobaciones pequeñas que se pueden revisar manualmente.

## 3. Diseño de los algoritmos

### 3.1. Mochila 0/1

Sea $K(i,c)$ el mejor valor que se puede obtener desde el objeto $i$, con capacidad restante $c$. Para $n$ objetos, pesos $w_i$ y valores $v_i$:

$$
K(i,c)=\begin{cases}
0 & i=n,\\
K(i+1,c) & w_i>c,\\
\max\{K(i+1,c),\ v_i+K(i+1,c-w_i)\} & w_i\le c.
\end{cases}
$$

Se comparan las dos posibilidades: dejar el objeto o tomarlo. En las dos se avanza al siguiente índice; esto evita usar el mismo objeto varias veces. La capacidad cero no es un caso base suficiente si se admiten objetos de peso cero.

La versión ingenua vuelve a calcular estados repetidos. La memoización guarda el resultado de cada pareja `(i, capacidad_restante)`. La tabulación usa filas de prefijos: la fila $i$ contiene las respuestas para los primeros $i$ objetos, obtenidas a partir de la fila $i-1$.

**Optimalidad:** cualquier selección factible incluye el objeto actual o lo excluye. Esos casos cubren todas las selecciones posibles. Suponiendo óptimos los subproblemas con menos objetos, tomar el máximo de ambas alternativas produce el óptimo del problema original.

**Ejemplo:** pesos `[10, 20, 30]`, valores `[60, 100, 120]` y capacidad `50`. Los objetos de pesos 20 y 30 suman valor **220**. Elegir primero por razón valor/peso puede tomar los de pesos 10 y 20, con valor 160, y perder el óptimo.

### 3.2. Cambio mínimo

Sea $C(a)$ el número mínimo de monedas para formar el monto $a$, y $D$ el conjunto de denominaciones:

$$
C(0)=0,\qquad
C(a)=\min_{d\in D,\ d\le a}\{1+C(a-d)\}.
$$

El mínimo de un conjunto vacío se interpreta como infinito. También se conserva infinito cuando ninguna alternativa completa el monto. Al salir de la función, infinito se convierte en `None`.

La versión ingenua prueba las distintas elecciones de moneda. La memoización conserva una respuesta por monto restante. La tabulación empieza en cero y avanza hasta el monto solicitado. Las denominaciones se validan, ordenan y deduplican antes de resolver.

**Optimalidad:** toda solución no vacía contiene alguna moneda $d$. Si el resto de esa solución no fuera mínimo para $a-d$, se podría reemplazar por uno mejor y reducir el total. Por eso basta tomar el mínimo entre todas las posibles primeras monedas y sus restos óptimos.

**Contraejemplo al método voraz:** con `[1, 3, 4]` y monto `6`, tomar primero la mayor moneda produce `4 + 1 + 1`, tres monedas. El óptimo es `3 + 3`, **dos monedas**. Las tres versiones implementadas encuentran este resultado.

### 3.3. Subsecuencia común más larga (LCSq)

Sea $Q(i,j)$ la longitud óptima para los primeros $i$ caracteres de $A$ y los primeros $j$ de $B$:

$$
Q(i,j)=\begin{cases}
0 & i=0\ \text{o}\ j=0,\\
1+Q(i-1,j-1) & A_{i-1}=B_{j-1},\\
\max\{Q(i-1,j),Q(i,j-1)\} & A_{i-1}\ne B_{j-1}.
\end{cases}
$$

Cuando los caracteres finales son diferentes se considera descartar uno de cada cadena. La memoización guarda las parejas de longitudes ya resueltas; la tabulación llena la matriz desde los prefijos vacíos.

**Optimalidad:** si los últimos caracteres coinciden, existe una subsecuencia óptima que los empareja y extiende un óptimo de los prefijos anteriores. Si difieren, una subsecuencia común no puede emparejarlos entre sí; debe omitir al menos uno de los dos. El máximo de esas opciones cubre el óptimo.

**Ejemplo:** `ABCDEF` y `ACE` tienen subsecuencia común `ACE`, de longitud **3**.

### 3.4. Subcadena común más larga (LCS)

Aquí el estado describe un **sufijo común** de los dos prefijos, no la mejor respuesta de todo el rectángulo. Sea $S(i,j)$:

$$
S(i,j)=\begin{cases}
0 & i=0\ \text{o}\ j=0,\\
1+S(i-1,j-1) & A_{i-1}=B_{j-1},\\
0 & A_{i-1}\ne B_{j-1}.
\end{cases}
$$

La respuesta es $\max_{1\le i\le n,\,1\le j\le m}S(i,j)$, o cero si alguna cadena está vacía. Un desacuerdo reinicia el sufijo a cero porque rompe la continuidad. La mejor subcadena puede terminar antes del final de cualquiera de las entradas.

La versión ingenua calcula recursivamente el sufijo de cada pareja de posiciones, sin guardar resultados. La memoización reutiliza esos sufijos. La tabulación conserva las longitudes en una matriz y actualiza el máximo global.

**Optimalidad:** cada subcadena común termina en alguna pareja de posiciones. El estado calcula exactamente la mayor coincidencia consecutiva que termina allí. Al considerar todas las posiciones finales se incluye necesariamente una subcadena óptima.

**Ejemplo:** para `ABCDEF` y `ACE`, la respuesta es **1**, aunque su LCSq tenga longitud 3. Para `ABABC` y `BABCA`, la subcadena `BABC` tiene longitud **4**.

## 4. Complejidad teórica

Se usa $n$ para el número de objetos o la longitud de la primera cadena; $m$ para la longitud de la segunda; $W$ para la capacidad; $A$ para el monto; $k$ para el número de denominaciones distintas y $d_{\min}$ para la menor denominación. La tabla presenta cotas de peor caso para entradas de tamaño positivo. La memoria incluye la pila recursiva y las estructuras auxiliares del algoritmo.

| Problema | Versión | Tiempo | Memoria auxiliar |
| --- | --- | --- | --- |
| Mochila | Ingenua | $O(2^n)$ | $O(n)$ |
| Mochila | Memoización | $O(n(W+1))$ | $O(n(W+1))$ |
| Mochila | Tabulación | $O(n(W+1))$ | $O(n(W+1))$ |
| Cambio | Ingenua, $k\ge2$ | $O(k^{\lfloor A/d_{\min}\rfloor+1})$, cota superior | $O(k+A/d_{\min})$ |
| Cambio | Memoización | $O(kA)$ | $O(A+k)$ |
| Cambio | Tabulación | $O(kA)$ | $O(A+k)$ |
| LCSq | Ingenua | $O(2^{n+m})$, cota superior | $O(n+m)$ |
| LCSq | Memoización | $O(nm)$ | $O(nm+n+m)$ |
| LCSq | Tabulación | $O(nm)$ | $O(nm+n+m)$ |
| LCS | Ingenua por sufijos | $O(nm\min(n,m))$ | $O(\min(n,m))$ |
| LCS | Memoización | $O(nm)$ | $O(nm+n+m)$ |
| LCS | Tabulación | $O(nm)$ | $O(nm+n+m)$ |

Las cotas no incluyen el costo del tamaño en bits de los enteros. En mochila, la conversión y validación de listas agrega $O(n)$; en cambio, normalizar $r$ denominaciones suministradas agrega $O(r+k\log k)$ en tiempo y $O(r+k)$ en memoria, incluso si hay duplicados. Si no hay monedas, el algoritmo recursivo responde directamente; con una sola denominación, su recorrido es lineal en $A/d_{\min}$, no exponencial. La tabulación sigue recorriendo los montos.

Mochila y cambio son **seudopolinomiales**: dependen del valor numérico de la capacidad o del monto, no solamente de los bits necesarios para representarlos.

Para cadenas de igual longitud $N$, el peor caso de LCS ingenua por sufijos es $O(N^3)$, mientras que las dos versiones dinámicas son $O(N^2)$. No toda recursividad ingenua es exponencial. Con cadenas sin coincidencias, cada sufijo termina inmediatamente y las tres versiones de LCS hacen trabajo cuadrático.

Las cotas de memoización son máximos: puede visitar menos estados. Por ejemplo, LCSq sobre cadenas idénticas sigue únicamente la diagonal y requiere $O(N)$ estados, mientras que esta tabulación siempre llena toda la matriz.

## 5. Pruebas de corrección y optimalidad

### 5.1. Casos conocidos

Todos los casos se ejecutan sobre las tres versiones. `None` se distingue de cero: el primero indica imposibilidad; el segundo puede ser una respuesta válida.

{{CASOS}}

### 5.2. Casos aleatorios con referencia independiente

Se generan **100 entradas pequeñas por problema**, usando `random.Random` con semilla base `20261125` y desplazamientos de 0 a 3 según el problema. Son entradas reproducibles, no mediciones de rendimiento aleatorias.

| Problema | Generación | Verificación independiente |
| --- | --- | --- |
| Mochila | 0–8 objetos, pesos 0–5, valores 0–11, capacidad 0–12 | Enumerar todos los subconjuntos factibles y elegir su valor máximo. |
| Cambio | 0–5 denominaciones suministradas, valores 1–7, monto 0–12 | Búsqueda en anchura desde monto cero; cada nivel agrega una moneda. |
| LCSq | Dos cadenas de longitudes 0–7, alfabeto `ABC` | Enumerar las subsecuencias de la primera y comprobar cuáles aparecen en orden en la segunda. |
| LCS | Dos cadenas de longitudes 0–7, alfabeto `ABC` | Enumerar los segmentos contiguos de la primera y buscarlos en la segunda. |

Esto produce **1,200 comparaciones aleatorias** entre implementaciones y oráculos. Los 33 casos conocidos agregan **99 comparaciones**. También se comprueban entradas inválidas, conservación de las listas de entrada e independencia de las cachés entre llamadas.

Las pruebas aportan evidencia de corrección; las justificaciones de las recurrencias explican por qué el resultado es óptimo en general. Que las tres implementaciones coincidan entre sí no bastaría si compartieran el mismo error, de ahí el uso de referencias independientes.

## 6. Metodología de medición

1. Ejecutar todas las pruebas antes de los experimentos. Un fallo detiene el proceso.
2. Construir las entradas fuera de la región cronometrada. Las entradas completas se guardan en `resultados/escenarios.json`.
3. Hacer una llamada de calentamiento por combinación de entrada y versión, comprobando su respuesta.
4. Medir con `time.perf_counter_ns()`. A partir del calentamiento se eligen entre 1 y 32 llamadas por muestra, buscando aproximadamente 2 ms por lote cuando ese límite lo permite. Cada muestra se divide entre sus llamadas para obtener milisegundos por llamada.
5. Repetir la medición el número indicado en el apartado de entorno. Reportar la **mediana**; guardar también mínimo, máximo y todas las muestras. La cantidad de llamadas por lote queda registrada en los CSV.
6. Desactivar temporalmente el recolector de ciclos durante cada lote y recolectar entre muestras. La creación de tablas, validación, normalización y creación de cachés sí forman parte del tiempo medido. Cada llamada empieza con una caché nueva.
7. Comprobar la respuesta al finalizar cada lote. Las respuestas esperadas de los escenarios se obtienen directamente por su construcción, no de la versión que se está midiendo.
8. Generar las cuatro figuras y actualizar este reporte con los datos obtenidos. La escritura de archivos y las gráficas quedan fuera de las mediciones.

El calentamiento no conserva una caché para las muestras posteriores. Las cachés son locales a cada llamada de la función pública. Se mantiene el límite de recursión predeterminado de Python; los tamaños se eligieron para evitar profundidades excesivas en este entorno.

### 6.1. Familias de entradas

| Problema | Familia | Tamaños | Resultado esperado y propósito |
| --- | --- | --- | --- |
| Mochila | Pesos y valores iguales a 1; $W=\lfloor n/2\rfloor$ | 6, 10, 14, 18, 30, 60, 120 | Óptimo $\lfloor n/2\rfloor$. Muchas decisiones de tomar/dejar y estados repetidos. |
| Mochila | Los mismos objetos; $W=0$ | Los anteriores | Óptimo 0. Ningún objeto cabe; hay una sola rama útil. |
| Cambio | Monedas `[1, 3, 4]` | 6, 12, 18, 24, 60, 120, 240 | Para estos montos, óptimo $\lceil A/4\rceil$: 6 se forma con 3+3 y los restantes son múltiplos de 4. |
| Cambio | Monedas `[1]` | Los anteriores | Óptimo $A$. Una sola alternativa por estado. |
| LCSq | `A` repetida contra `B` repetida, ambas de longitud $n$ | 3, 5, 7, 9, 30, 60, 120 | Óptimo 0. Ramificación repetida de la versión ingenua. |
| LCSq | Dos cadenas de `A` repetida | Los anteriores | Óptimo $n$. La recursión sigue solo la diagonal. |
| LCS | Dos cadenas de `A` repetida | 8, 16, 32, 64, 128 | Óptimo $n$. Se vuelven a recorrer sufijos largos sin memoización. |
| LCS | `A` repetida contra `B` repetida | Los anteriores | Óptimo 0. Los sufijos terminan inmediatamente. |

Los escenarios repetidos o uniformes aíslan comportamientos concretos; no representan una distribución promedio de datos reales.

### 6.2. Límites fijados antes de medir

No se ejecuta mochila ingenua de capacidad media con más de **18 objetos**, cambio ingenuo con varias monedas por encima de **24**, ni LCSq ingenua sin coincidencias por encima de **9 caracteres por cadena**. Las familias sencillas sí se ejecutan en sus tamaños grandes y LCS ingenua se ejecuta hasta 128.

Las celdas **Omitida** indican una exclusión preventiva, no un tiempo medido ni un timeout observado. No se rellenan con ceros ni con estimaciones. Así se pueden comparar las versiones en tamaños compartidos y observar el crecimiento de las versiones dinámicas en tamaños mayores.

### 6.3. Entorno y ejecución

{{ENTORNO}}

Los detalles completos y las huellas SHA-256 de los archivos Python se conservan en `resultados/entorno.json`. Las huellas corresponden al código que generó esta corrida.

## 7. Resultados medidos

Las tablas presentan medianas en **milisegundos por llamada**, con seis decimales para que los tiempos pequeños no se redondeen a cero. Esto no implica precisión física de seis decimales. En las gráficas, el eje vertical es logarítmico y las bandas sombreadas muestran mínimo–máximo observado, **no intervalos de confianza**. Las líneas conectan únicamente los tamaños medidos.

{{TIEMPOS}}

### 7.1. Comparaciones de esta ejecución

{{OBSERVACIONES}}

Los cocientes corresponden a una entrada y un equipo concretos. No se deben extrapolar como un factor de mejora constante para cualquier tamaño o familia.

### 7.2. Interpretación

En mochila con capacidad media, cambio con varias denominaciones y LCSq sin coincidencias, la recursión ingenua repite subproblemas. Guardar una respuesta por estado evita expandir de nuevo esas ramas. La separación de tiempos en los tamaños compartidos se interpreta junto con esta diferencia estructural.

Las familias sencillas ayudan a poner esa comparación en contexto. En mochila con capacidad cero y cambio con una sola denominación hay pocas decisiones. En LCSq con cadenas idénticas, la recursión visita solo la diagonal; llenar toda una tabla puede costar más que seguir esa rama. Por ello no se puede afirmar que tabulación sea siempre la más rápida.

En LCS con caracteres repetidos, la versión ingenua recorre muchas veces sufijos comunes. Con cadenas sin coincidencias, cada cálculo termina enseguida. La diferencia ilustra que el tamaño de la entrada por sí solo no describe su dificultad.

Memoización y tabulación comparten cotas de peor caso en estos problemas, pero difieren en los estados efectivamente visitados y en sus costos constantes. La primera usa llamadas y una caché; la segunda ejecuta bucles y accede a tablas. En mediciones muy cortas, ruido del sistema y costos de preparación pueden dominar diferencias pequeñas.

## 8. Limitaciones

- Se evalúa el valor óptimo; no se mide reconstrucción de soluciones.
- No se midió memoria residente ni pico de asignaciones. La comparación de memoria es teórica.
- Las implementaciones recursivas están sujetas al límite de recursión de Python. Los tamaños usados no garantizan que cualquier entrada grande sea ejecutable.
- Se realizó una corrida de experimentos con varias muestras en un equipo, sin controlar frecuencia del procesador ni otros procesos. Los tiempos exactos varían al repetirla.
- Los ejemplos sintéticos permiten estudiar casos favorables y desfavorables, pero no estimar rendimiento promedio en aplicaciones reales.
- La tabulación usa matrices completas en mochila y cadenas. Esto mantiene visible la recurrencia, aunque ocupa más memoria que una implementación con filas reutilizadas.

## 9. Conclusiones

Las tres versiones producen los mismos óptimos en los casos comprobados. La diferencia principal está en la reutilización del trabajo: la recursión ingenua recalcula estados, la memoización almacena los estados solicitados y la tabulación los organiza en un orden que permite resolver sus dependencias.

La programación dinámica tiene una ventaja clara cuando la entrada provoca muchas repeticiones, pero la estructura del caso también importa. Las cadenas idénticas de LCSq y el cambio con una sola denominación muestran por qué no basta comparar nombres de técnicas. También conviene distinguir el valor numérico de los parámetros de su tamaño en bits, como ocurre en los algoritmos seudopolinomiales de mochila y cambio.

Finalmente, LCSq y LCS requieren estados diferentes: saltar caracteres conserva una subsecuencia, mientras que una subcadena necesita continuidad. Confundir esas recurrencias puede producir una respuesta plausible pero incorrecta.

## 10. Reproducción y archivos

Desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python main.py
```

Para comprobar solamente los algoritmos:

```bash
python main.py --solo-pruebas
```

Para regenerar el reporte usando más muestras:

```bash
python main.py --repeticiones 9
```

- `algoritmos/`: las doce implementaciones, agrupadas en cuatro archivos, y sus validaciones.
- `pruebas/`: casos conocidos, generación aleatoria y oráculos independientes.
- `experimentos/ejecutar.py`: mediciones, CSV, figuras y generación del reporte.
- `docs/reporte_base.md`: contenido base del reporte; editar aquí para conservar cambios al regenerar.
- `resultados/tiempos.csv`: medianas, extremos y omisiones.
- `resultados/muestras.csv`: muestras individuales normalizadas por llamada.
- `resultados/escenarios.json`: todas las entradas de rendimiento y sus respuestas esperadas.
- `resultados/entorno.json`: entorno, configuración y huellas del código.
- `resultados/graficas/`: figuras PNG para el reporte y versiones SVG.
- `REPORTE.md`: reporte completo generado con resultados reales.

Las recurrencias, demostraciones y análisis de este reporte se derivan de las definiciones de los problemas. La implementación usa la biblioteca estándar de Python para cachés, mediciones y pruebas; Matplotlib se utiliza únicamente para las gráficas.
