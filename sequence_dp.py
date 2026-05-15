import time

def score(a,b,match=2,mismatch=-1):
    return match if a == b else mismatch

def sequence_alignment_dp(X,Y,match=2,mismatch=-1,gap=-2):
    n = len(X)
    m = len(Y)

    dp = [[0 for _ in range(m+1)] for _ in range(n+1)]

    for i in range(1, n+1):
        dp[i][0] = i*gap

    for j in range(1, m+1):
        dp[0][j] = j*gap

    for i in range(1, n+1):
        for j in range(1, m+1):
            diagonal = dp[i-1][j-1] + score(
                X[i-1],
                Y[j-1],
                match,
                mismatch
            )

            arriba = dp[i-1][j] + gap
            izquierda = dp[i][j-1] + gap

            dp[i][j] = max(diagonal, arriba, izquierda)

    return dp[n][m]


X = input("Ingresa la primera cadena: ").upper()
Y = input("Ingresa la segunda cadena: ").upper()

inicio = time.perf_counter()
puntaje = sequence_alignment_dp(X,Y)
fin = time.perf_counter()
tiempo = fin - inicio

print("Secuencia X: ", X)
print("Secuencia Y: ",Y)
print("Puntaje: ",puntaje)
print("Tiempo de ejecución: ", tiempo)