import random
import time


def sequence_alignment_greedy(X, Y, match=2, mismatch=-1, gap=-2):
    i = 0
    j = 0
    puntaje = 0

    while i < len(X) and j < len(Y):
        if X[i] == Y[j]:
            puntaje += match
            i += 1
            j += 1
        else:
            if mismatch >= gap:
                puntaje += mismatch
                i += 1
                j += 1
            else:
                puntaje += gap
                i += 1

    while i < len(X):
        puntaje += gap
        i += 1

    while j < len(Y):
        puntaje += gap
        j += 1

    return puntaje


def ejecutar_manual():
    X = input("Ingresa la primera cadena: ").upper()
    Y = input("Ingresa la segunda cadena: ").upper()

    inicio = time.perf_counter()
    puntaje = sequence_alignment_greedy(X, Y)
    fin = time.perf_counter()

    print("\nSecuencia X:", X)
    print("Secuencia Y:", Y)
    print("Puntaje:", puntaje)
    print(f"Tiempo de ejecución: {fin - inicio:.10f} segundos")


def ejecutar_benchmark():
    random.seed(123)

    bases = ["A", "C", "G", "T"]
    tamaños = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000]

    for tamaño in tamaños:
        X = "".join(random.choice(bases) for _ in range(tamaño))
        Y = "".join(random.choice(bases) for _ in range(tamaño))

        inicio = time.perf_counter()
        puntaje = sequence_alignment_greedy(X, Y)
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