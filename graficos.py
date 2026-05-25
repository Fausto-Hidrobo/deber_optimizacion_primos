"""
graficos.py
Crea graficos con Matplotlib para comparar los tiempos de ejecucion.
"""

import csv
from collections import defaultdict
from statistics import mean
import matplotlib.pyplot as plt

ARCHIVO_TIEMPOS = "tiempos_ejecucion.csv"


def cargar_tiempos() -> dict[str, list[float]]:
    """Carga los tiempos desde un archivo CSV."""
    datos = defaultdict(list)
    with open(ARCHIVO_TIEMPOS, "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            datos[fila["version"]].append(float(fila["tiempo_segundos"]))
    return datos


def grafico_distribucion(datos: dict[str, list[float]]) -> None:
    """Genera un grafico de distribucion de tiempos por version."""
    etiquetas = list(datos.keys())
    valores = [datos[etiqueta] for etiqueta in etiquetas]

    plt.figure(figsize=(8, 5))
    plt.boxplot(valores, tick_labels=etiquetas)
    plt.title("Distribucion de tiempos de ejecucion")
    plt.ylabel("Tiempo en segundos")
    plt.grid(axis="y", alpha=0.3)
    plt.savefig("distribucion_tiempos.png", dpi=300, bbox_inches="tight")
    plt.close()


def grafico_comparativo(datos: dict[str, list[float]]) -> None:
    """Genera un grafico de barras con los promedios de tiempo."""
    etiquetas = list(datos.keys())
    promedios = [mean(datos[etiqueta]) for etiqueta in etiquetas]

    plt.figure(figsize=(8, 5))
    plt.bar(etiquetas, promedios)
    plt.title("Comparativa de tiempos promedio")
    plt.ylabel("Tiempo promedio en segundos")
    plt.grid(axis="y", alpha=0.3)
    plt.savefig("comparativa_tiempos.png", dpi=300, bbox_inches="tight")
    plt.close()


def main() -> None:
    datos = cargar_tiempos()
    grafico_distribucion(datos)
    grafico_comparativo(datos)
    print("Graficos generados: distribucion_tiempos.png y comparativa_tiempos.png")


if __name__ == "__main__":
    main()
