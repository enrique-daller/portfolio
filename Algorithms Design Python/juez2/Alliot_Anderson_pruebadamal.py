N, M = map(int, input().strip().split())
bancos = []

for _ in range(N):
    fila = list(map(int, input().strip().split()))
    bancos.append(fila)

objetivos = list(map(int, input().strip().split()))

def alAtaque(bancos, fila, columna, n, m):
    if bancos[fila][columna] != 'X':  # Verificar que no esté ya marcada
        bancos[fila][columna] = 'X'
        if fila + 1 < n and bancos[fila + 1][columna] != 'X': bancos[fila + 1][columna] = 'X'
        if columna + 1 < m and bancos[fila][columna + 1] != 'X': bancos[fila][columna + 1] = 'X'
        if fila - 1 >= 0 and bancos[fila - 1][columna] != 'X': bancos[fila - 1][columna] = 'X'
        if columna - 1 >= 0 and bancos[fila][columna - 1] != 'X': bancos[fila][columna - 1] = 'X'
        if fila + 1 < n and columna + 1 < m and bancos[fila + 1][columna + 1] != 'X': bancos[fila + 1][columna + 1] = 'X'
        if fila - 1 >= 0 and columna - 1 >= 0 and bancos[fila - 1][columna - 1] != 'X': bancos[fila - 1][columna - 1] = 'X'
        if fila + 1 < n and columna - 1 >= 0 and bancos[fila + 1][columna - 1] != 'X': bancos[fila + 1][columna - 1] = 'X'
        if fila - 1 >= 0 and columna + 1 < m and bancos[fila - 1][columna + 1] != 'X': bancos[fila - 1][columna + 1] = 'X'

def explotaBancos(bancos, objetivo, N, M):
    encontrado = False

    for i in range(N):
        for j in range(M):
            if bancos[i][j] == objetivo:
                alAtaque(bancos, i, j, N, M)
                encontrado = True
                break
        if encontrado:
            break

    if not encontrado:
        for i in range(N):
            for j in range(M):
                if bancos[i][j] != 'X' and bancos[i][j] < objetivo:
                    alAtaque(bancos, i, j, N, M)
                    return

for objetivo in objetivos:
    explotaBancos(bancos, objetivo, N, M)

for fila in bancos:
    print(" ".join(map(str, fila)))  # Asegurarse de que la salida esté en el formato correcto
