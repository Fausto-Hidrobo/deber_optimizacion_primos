
import time

LIMITE = 100_000


def es_primo(numero: int) -> bool:
    """Retorna True si el numero es primo usando un metodo basico."""
    if numero < 2:
        return False

    # Version sin optimizar: prueba todos los divisores posibles hasta n - 1.
    for divisor in range(2, numero):
        if numero % divisor == 0:
            return False
    return True


def buscar_primos(limite: int) -> list[int]:
    """Busca todos los numeros primos desde 1 hasta limite."""
    primos = []
    for numero in range(1, limite + 1):
        if es_primo(numero):
            primos.append(numero)
    return primos


if __name__ == "__main__":
    inicio = time.perf_counter()
    resultado = buscar_primos(LIMITE)
    fin = time.perf_counter()

    print(f"Cantidad de numeros primos encontrados: {len(resultado)}")
    print(f"Tiempo de ejecucion codigo original: {fin - inicio:.6f} segundos")
