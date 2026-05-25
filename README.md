# Optimización de Código en Python - Números Primos

Este repositorio contiene la comparación entre una versión original no optimizada y una versión optimizada para buscar números primos en el rango de 1 a 100000.

## Estructura del proyecto

```text
.
├── codigo_original.py
├── codigo_optimizado.py
├── medir_tiempos.py
├── profiling_optimizado.py
├── graficos.py
├── tiempos_ejecucion.csv
├── profiling_optimizado.txt
├── comparativa_tiempos.png
├── distribucion_tiempos.png
├── DOCUMENTACION.md
├── DOCUMENTACION.pdf
├── requirements.txt
└── README.md
```

## Instalación

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

En Linux o macOS:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

Ejecutar código original:

```bash
python codigo_original.py
```

Ejecutar código optimizado:

```bash
python codigo_optimizado.py
```

Medir tiempos:

```bash
python medir_tiempos.py
```

Generar profiling con cProfile:

```bash
python profiling_optimizado.py
```

Generar gráficos:

```bash
python graficos.py
```

## Comandos Git sugeridos

```bash
git init
git add codigo_original.py README.md requirements.txt
git commit -m "Agregar código original de búsqueda de números primos"

git checkout -b optimizacion-codigo
git add codigo_optimizado.py medir_tiempos.py profiling_optimizado.py graficos.py DOCUMENTACION.md
git commit -m "Optimización del código de números primos"

git add tiempos_ejecucion.csv profiling_optimizado.txt comparativa_tiempos.png distribucion_tiempos.png DOCUMENTACION.pdf
git commit -m "Agregar resultados de medición, profiling y documentación"
```

## Resultado general

La versión optimizada reduce significativamente el tiempo de ejecución, debido al uso de la raíz cuadrada como límite de iteración, list comprehensions y operaciones vectorizadas con NumPy.
