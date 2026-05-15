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


X = input("Ingresa la primera cadena: ").upper()
Y = input("Ingresa la segunda cadena: ").upper()

inicio = time.perf_counter()
puntaje = sequence_alignment_greedy(X, Y)
fin = time.perf_counter()

print("Secuencia X:", X)
print("Secuencia Y:", Y)
print("Puntaje:", puntaje)
print(f"Tiempo de ejecución: {fin - inicio:.10f} segundos")