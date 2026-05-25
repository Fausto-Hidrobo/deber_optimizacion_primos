"""
medir_tiempos.py
Ejecuta varias mediciones del codigo original y optimizado.
Genera el archivo tiempos_ejecucion.csv para usarlo en los graficos.
"""

import csv
import time
from statistics import mean
from codigo_original import buscar_primos, LIMITE
from codigo_optimizado import buscar_primos_optimizado

REPETICIONES = 3
ARCHIVO_SALIDA = "tiempos_ejecucion.csv"


def medir(funcion, limite: int) -> float:
    """Mide el tiempo de ejecucion de una funcion."""
    inicio = time.perf_counter()
    funcion(limite)
    fin = time.perf_counter()
    return fin - inicio


def main() -> None:
    registros = []

    for repeticion in range(1, REPETICIONES + 1):
        tiempo_original = medir(buscar_primos, LIMITE)
        registros.append(["Original", repeticion, tiempo_original])
        print(f"Original - repeticion {repeticion}: {tiempo_original:.6f} s")

        tiempo_optimizado = medir(buscar_primos_optimizado, LIMITE)
        registros.append(["Optimizado", repeticion, tiempo_optimizado])
        print(f"Optimizado - repeticion {repeticion}: {tiempo_optimizado:.6f} s")

    with open(ARCHIVO_SALIDA, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["version", "repeticion", "tiempo_segundos"])
        escritor.writerows(registros)

    promedio_original = mean([r[2] for r in registros if r[0] == "Original"])
    promedio_optimizado = mean([r[2] for r in registros if r[0] == "Optimizado"])

    print("\nResumen")
    print(f"Promedio original: {promedio_original:.6f} s")
    print(f"Promedio optimizado: {promedio_optimizado:.6f} s")
    print(f"Mejora aproximada: {promedio_original / promedio_optimizado:.2f} veces mas rapido")


if __name__ == "__main__":
    main()
