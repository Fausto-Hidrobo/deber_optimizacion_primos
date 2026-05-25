# Documentación del Proyecto: Optimización de Código en Python

## 1. Introducción

El presente proyecto tiene como finalidad analizar y optimizar un programa desarrollado en Python para la búsqueda de números primos dentro del rango de 1 a 100000. Inicialmente, se trabajó con un archivo denominado `codigo_original.py`, el cual utiliza una estrategia básica para verificar si cada número es primo.

El código original recorre todos los números del rango y, para cada uno, comprueba si tiene divisores mediante ciclos repetitivos. Aunque esta solución es funcional y permite obtener correctamente los números primos, presenta problemas de rendimiento debido a que realiza una gran cantidad de iteraciones innecesarias.

En la primera ejecución del código original se obtuvo el siguiente resultado:

| Versión | Cantidad de primos encontrados | Tiempo de ejecución |
|:---|---:|---:|
| Código original | 9592 | 23.851619 segundos |

El resultado confirma que existen 9592 números primos entre 1 y 100000. Sin embargo, el tiempo de ejecución evidencia que el algoritmo original no es eficiente para rangos grandes, ya que consume demasiados recursos al comprobar divisores que no son necesarios.

---

## 2. Optimización del código

Para mejorar el rendimiento del programa, se creó una rama en Git denominada `optimizacion-codigo`. En esta rama se trabajó sobre una versión optimizada del algoritmo, almacenada en el archivo `codigo_optimizado.py`.

Las técnicas aplicadas fueron las siguientes:

### 2.1 Reducción del rango del bucle

En el código original, la verificación de divisibilidad podía recorrer demasiados valores para determinar si un número era primo. En la versión optimizada se redujo el rango del ciclo, considerando que para comprobar si un número `n` es primo no es necesario evaluar divisores mayores que la raíz cuadrada de `n`.

Esta mejora permite disminuir considerablemente la cantidad de operaciones realizadas por el programa, ya que evita recorrer divisores innecesarios.

### 2.2 Uso de list comprehensions

Se utilizaron list comprehensions para simplificar la creación de listas y mejorar la claridad del código. Esta técnica permite escribir instrucciones más compactas y eficientes en comparación con ciclos tradicionales usados para construir listas elemento por elemento.

Además, el uso de list comprehensions contribuye a que el código sea más legible y fácil de mantener.

### 2.3 Uso de NumPy

También se incorporó la librería NumPy para trabajar con arreglos y operaciones más eficientes. NumPy permite manejar estructuras de datos optimizadas, lo cual ayuda a reducir el tiempo de ejecución cuando se realizan operaciones sobre rangos amplios de números.

La ejecución del código optimizado produjo el siguiente resultado:

| Versión | Cantidad de primos encontrados | Tiempo de ejecución |
|:---|---:|---:|
| Código optimizado | 9592 | 0.001630 segundos |

El resultado demuestra que el código optimizado mantiene la misma salida que el código original, pero con un tiempo de ejecución mucho menor.

---

## 3. Resultados

Para obtener una comparación más confiable, se ejecutaron tres repeticiones tanto del código original como del código optimizado. Los tiempos obtenidos fueron almacenados en el archivo `tiempos_ejecucion.csv`.

### 3.1 Comparativa de tiempos

| Versión | Repetición 1 | Repetición 2 | Repetición 3 | Promedio aproximado |
|:---|---:|---:|---:|---:|
| Original | 19.8566 s | 20.2569 s | 20.7930 s | 20.3021 s |
| Optimizado | 0.0016 s | 0.0018 s | 0.0025 s | 0.00198 s |

Los resultados muestran una diferencia considerable entre ambas versiones. El código original tarda aproximadamente 20 segundos en promedio, mientras que el código optimizado tarda cerca de 0.002 segundos.

Esta mejora se debe principalmente a la reducción de operaciones innecesarias, al uso de una lógica más eficiente para detectar números primos y al aprovechamiento de estructuras optimizadas mediante NumPy.

### 3.2 Gráficos generados

Se generaron dos gráficos mediante Matplotlib:

| Gráfico | Archivo generado | Descripción |
|:---|:---|:---|
| Comparativa de tiempos promedio | `comparativa_tiempos.png` | Muestra la diferencia entre el tiempo promedio del código original y el código optimizado. |
| Distribución de tiempos de ejecución | `distribucion_tiempos.png` | Muestra la distribución de los tiempos obtenidos en las tres repeticiones realizadas. |

En la gráfica comparativa se observa que el tiempo del código original es mucho mayor que el del código optimizado. Debido a que el tiempo optimizado es demasiado pequeño, visualmente aparece casi pegado al valor cero.

En la gráfica de distribución se observa que los tiempos del código original se mantienen entre 19.85 y 20.79 segundos, mientras que los tiempos del código optimizado permanecen alrededor de 0.002 segundos.

---

## 4. Análisis con cProfile

Para analizar el rendimiento interno del código optimizado se utilizó la herramienta `cProfile`. Esta herramienta permite identificar cuántas llamadas a funciones se realizaron y cuáles consumieron mayor tiempo durante la ejecución.

El resultado principal del profiling fue el siguiente:

```txt
11 function calls in 0.003 seconds

Ordered by: cumulative time

ncalls  tottime  percall  cumtime  percall filename:lineno(function)
1       0.000    0.000    0.003    0.003 profiling_optimizado.py:14(ejecutar)
1       0.002    0.002    0.003    0.003 codigo_optimizado.py:14(buscar_primos_optimizado)
1       0.000    0.000    0.001    0.001 fromnumeric.py:1993(nonzero)
1       0.000    0.000    0.001    0.001 fromnumeric.py:48(_wrapfunc)
1       0.000    0.000    0.000    0.000 {method 'nonzero' of 'numpy.ndarray' objects}
1       0.000    0.000    0.000    0.000 numeric.py:170(ones)
1       0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
1       0.000    0.000    0.000    0.000 {built-in method numpy.empty}
1       0.000    0.000    0.000    0.000 {built-in method builtins.getattr}
1       0.000    0.000    0.000    0.000 multiarray.py:1085(copyto)
1       0.000    0.000    0.000    0.000 fromnumeric.py:1989(_nonzero_dispatcher)
```

### 4.1 Funciones con mayor consumo de tiempo

| Función | Archivo | Tiempo acumulado | Interpretación |
|:---|:---|---:|:---|
| `ejecutar` | `profiling_optimizado.py` | 0.003 s | Función principal usada para ejecutar el análisis con cProfile. |
| `buscar_primos_optimizado` | `codigo_optimizado.py` | 0.003 s | Función encargada de calcular los números primos en la versión optimizada. |
| `nonzero` | `fromnumeric.py` | 0.001 s | Función interna de NumPy usada para obtener posiciones o valores válidos dentro del arreglo. |
| `ones` | `numeric.py` | 0.000 s | Función interna de NumPy usada para crear arreglos iniciales. |

El análisis muestra que se realizaron únicamente 11 llamadas a funciones en un tiempo aproximado de 0.003 segundos. La función con mayor tiempo acumulado fue `buscar_primos_optimizado`, ubicada en el archivo `codigo_optimizado.py`.

También se identificaron llamadas internas de NumPy, como `nonzero` y `ones`, lo cual confirma que el código optimizado utiliza arreglos para acelerar el procesamiento.

En general, el profiling evidencia que la versión optimizada tiene una ejecución rápida y concentrada en pocas funciones, reduciendo significativamente la carga computacional frente al código original.

---

## 5. Conclusiones

La optimización aplicada al programa permitió reducir de manera significativa el tiempo de ejecución en la búsqueda de números primos entre 1 y 100000.

Mientras que el código original tardó 23.851619 segundos en una ejecución inicial y alrededor de 20.3021 segundos en promedio durante las pruebas repetidas, el código optimizado alcanzó tiempos cercanos a 0.002 segundos.

El uso de una estrategia más eficiente, basada en reducir el rango de búsqueda hasta la raíz cuadrada del número, permitió eliminar muchas operaciones innecesarias. Además, el uso de list comprehensions ayudó a mejorar la escritura del código, y la incorporación de NumPy permitió aprovechar estructuras de datos más eficientes para el procesamiento.

El análisis con `cProfile` confirmó que el código optimizado realiza pocas llamadas a funciones y concentra el procesamiento en la función principal de búsqueda de números primos. Esto demuestra que la optimización no solo redujo el tiempo total, sino que también simplificó la carga interna del programa.

Como recomendación para futuros desarrollos, se sugiere analizar siempre la complejidad del algoritmo antes de trabajar con rangos grandes de datos. También es recomendable utilizar herramientas de medición como `time`, `cProfile` y gráficos comparativos, ya que permiten justificar de manera objetiva las mejoras realizadas en el código.

---

## 6. Repositorio de GitHub

https://github.com/Fausto-Hidrobo/deber_optimizacion_primos

