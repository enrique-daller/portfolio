def esFactible(tablero, contadorRecompensas, longSol, filas, columnas, nuevaFila, nuevaColumna):
    if nuevaFila < 0 or nuevaFila >= filas or nuevaColumna < 0 or nuevaColumna >= columnas:
        return False

    if (tablero[nuevaFila][nuevaColumna] == 'w') or (tablero[nuevaFila][nuevaColumna] == 'x'):
        return False

    if (tablero[nuevaFila][nuevaColumna] == 'e') and contadorRecompensas > 0:
        return False

    if (tablero[nuevaFila][nuevaColumna] == 'f') and longSol[0] >= longSol[1]:
        return False

    return True


def BTMejor(tablero, tableroMejor, mov_rel, contadorRecompensas, longSol, filas, columnas, salida, posActual):
    intento = 0
    while (intento < 4):
        filaActual = posActual[0]
        columnaActual = posActual[1]
        nuevaFila = filaActual + mov_rel[intento][0]
        nuevaColumna = columnaActual + mov_rel[intento][1]

        if esFactible(tablero, contadorRecompensas, longSol, filas, columnas, nuevaFila, nuevaColumna):

            oldValue = tablero[nuevaFila][nuevaColumna]
            if tablero[nuevaFila][nuevaColumna] == 'r':
                contadorRecompensas -= 1
            tablero[nuevaFila][nuevaColumna] = 'x'
            longSol[0] += 1
            if (nuevaFila == salida[0]) and (nuevaColumna == salida[1]):
                if longSol[0] < longSol[1]:
                    longSol[1] = longSol[0]
            else:
                BTMejor(tablero, tableroMejor, mov_rel, contadorRecompensas, longSol, filas, columnas, salida,
                        (nuevaFila, nuevaColumna))
            if oldValue == 'r':
                contadorRecompensas += 1
            tablero[nuevaFila][nuevaColumna] = oldValue
            longSol[0] -= 1
        intento += 1


n, m = map(int, input().strip().split())

tablero = []

for _ in range(n):
    fila = [' '] * m
    tablero.append(fila)

salida = (0, 0)
entrada = (0, 0)
contadorRecompensas = 0

for i in range(n):
    trozos = input().split()
    for j in range(m):
        tablero[i][j] = trozos[j]
        if tablero[i][j] == 's':
            entrada = (i, j)
        if tablero[i][j] == 'e':
            salida = (i, j)

for i in range(n):
    for j in range(m):
        if tablero[i][j] == 't':
            posX = i - 1
            posY = j - 1

            for ii in range(posX, posX + 3):
                for jj in range(posY, posY + 3):
                    if (ii >= 0) and (jj >= 0) and (ii < n) and (jj < m):
                        tablero[ii][jj] = 'w'

for i in range(n):
    for j in range(m):
        if tablero[i][j] == 'r':
            contadorRecompensas += 1

longSol = [1, n * m]
mejorTablero = []
for i in range(n):
    fila = ['x'] * m
    mejorTablero.append(fila)

tablero[entrada[0]][entrada[1]] = 'x'
mov_rel = [(1, 0), (-1, 0), (0, 1), (0, -1)]
print(tablero)

BTMejor(tablero, mejorTablero, mov_rel, contadorRecompensas, longSol, n, m, salida, entrada)

print(longSol[1])
