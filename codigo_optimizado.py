"""
Optimizaciones aplicadas:
1. Reduccion del rango de evaluacion hasta la raiz cuadrada del limite.
2. Uso de list comprehension para construir la lista final de primos.
3. Uso de NumPy para trabajar con arreglos booleanos y marcar multiplos.
"""

import time
import numpy as np

LIMITE = 100_000


def buscar_primos_optimizado(limite: int) -> list[int]:
    """Busca numeros primos mediante una criba vectorizada con NumPy."""
    if limite < 2:
        return []

    # Array booleano: inicialmente se asume que todos son primos.
    es_primo = np.ones(limite + 1, dtype=bool)
    es_primo[0:2] = False

    # Solo se itera hasta la raiz cuadrada del limite.
    raiz = int(np.sqrt(limite)) + 1
    for numero in range(2, raiz):
        if es_primo[numero]:
            # NumPy permite marcar multiplos mediante slicing vectorizado.
            es_primo[numero * numero:limite + 1:numero] = False

    # List comprehension para convertir los indices primos a una lista Python.
    return [int(numero) for numero in np.nonzero(es_primo)[0]]


if __name__ == "__main__":
    inicio = time.perf_counter()
    resultado = buscar_primos_optimizado(LIMITE)
    fin = time.perf_counter()

    print(f"Cantidad de numeros primos encontrados: {len(resultado)}")
    print(f"Tiempo de ejecucion codigo optimizado: {fin - inicio:.6f} segundos")
