import random
import time

random.seed(123)

def score(a, b, match=2, mismatch=-1):
    return match if a == b else mismatch


def sequence_alignment_dp(X, Y, match=2, mismatch=-1, gap=-2):
    n = len(X)
    m = len(Y)

    dp = [[0 for _ in range(m + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        dp[i][0] = i * gap

    for j in range(1, m + 1):
        dp[0][j] = j * gap

    for i in range(1, n + 1):
        for j in range(1, m + 1):

            diagonal = dp[i - 1][j - 1] + score(
                X[i - 1],
                Y[j - 1],
                match,
                mismatch
            )

            arriba = dp[i - 1][j] + gap
            izquierda = dp[i][j - 1] + gap

            dp[i][j] = max(diagonal, arriba, izquierda)

    return dp[n][m]


def ejecutar_manual():
    X = input("Ingresa la primera cadena: ").upper()
    Y = input("Ingresa la segunda cadena: ").upper()

    inicio = time.perf_counter()
    puntaje = sequence_alignment_dp(X, Y)
    fin = time.perf_counter()

    print("\nSecuencia X:", X)
    print("Secuencia Y:", Y)
    print("Puntaje:", puntaje)
    print(f"Tiempo de ejecución: {fin - inicio:.10f} segundos")


def ejecutar_benchmark():
    bases = ["A", "C", "G", "T"]
    tamaños = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000]

    for tamaño in tamaños:

        X = "".join(random.choice(bases) for _ in range(tamaño))
        Y = "".join(random.choice(bases) for _ in range(tamaño))

        inicio = time.perf_counter()
        puntaje = sequence_alignment_dp(X, Y)
        fin = time.perf_counter()

        print(f"\nTamaño: {tamaño}")
        print("X:", X)
        print("Y:", Y)
        print("Puntaje:", puntaje)
        print(f"Tiempo: {fin - inicio:.10f} segundos")


print("Selecciona una opción:")
print("1. Ingresar cadenas manualmente")
print("2. Ejecutar benchmark")

opcion = input("Opción: ")

if opcion == "1":
    ejecutar_manual()

elif opcion == "2":
    ejecutar_benchmark()

else:
    print("Opción no válida")