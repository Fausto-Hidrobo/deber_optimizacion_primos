"""
profiling_optimizado.py
Analiza el rendimiento del codigo optimizado con cProfile.
El resultado se guarda en profiling_optimizado.txt.
"""

import cProfile
import pstats
from codigo_optimizado import buscar_primos_optimizado, LIMITE

ARCHIVO_PROFILING = "profiling_optimizado.txt"


def ejecutar() -> None:
    """Funcion envoltorio para perfilar la busqueda optimizada."""
    buscar_primos_optimizado(LIMITE)


if __name__ == "__main__":
    profiler = cProfile.Profile()
    profiler.enable()
    ejecutar()
    profiler.disable()

    with open(ARCHIVO_PROFILING, "w", encoding="utf-8") as archivo:
        estadisticas = pstats.Stats(profiler, stream=archivo)
        estadisticas.strip_dirs().sort_stats("cumtime").print_stats(15)

    print(f"Archivo generado: {ARCHIVO_PROFILING}")
