N, M = map(int, input().strip().split())

casillas = []
for _ in range(N):
    fila = list(map(int, input().strip().split()))
    casillas.append(fila)
casillas[0][0]=10


movimientos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

distMinima = [N * M, -1]

posXInicial = 0
posYInicial = 0


def esFactible(nuevaColumna, nuevaFila, casillas, N, M, turno):
    if turno % 2 == 0:
        if  nuevaFila<0 or nuevaColumna <0 or nuevaFila >=N or nuevaColumna>=M :
            return False
        if casillas[nuevaFila][nuevaColumna] == -1 or casillas[nuevaFila][nuevaColumna] == 10:
            return False

    if turno % 2 == 1:
        if nuevaFila < 0 or nuevaColumna < 0 or nuevaFila >= N or nuevaColumna >= M:
            return False
        if  casillas[nuevaFila][nuevaColumna] == 10:
            return False

    return True
def backtracking(N, M, casillas, movimientos, distMinima, x, y, turno, distanciaTotal,destX,destY):
    contador = 0
    while (contador < 4):
        nuevaFila = x + movimientos[contador][0]
        nuevaColumna = y + movimientos[contador][1]
        if esFactible(nuevaColumna, nuevaFila, casillas, N, M, turno):
            oldValue = casillas[nuevaFila][nuevaColumna]
            distanciaTotal += 1
            casillas[nuevaFila][nuevaColumna] = 10

            if nuevaFila==destX and nuevaColumna == destY:
                if distanciaTotal < distMinima[0]:
                    distMinima[0] = distanciaTotal
                    distMinima[1] = distanciaTotal
            else:
                backtracking(N, M, casillas, movimientos, distMinima, nuevaFila, nuevaColumna, turno+1, distanciaTotal,destX,destY)

            casillas[nuevaFila][nuevaColumna]=oldValue
            distanciaTotal-=1
        contador+=1
    return distMinima[0]
destinox = -1
destinoy = -1
for fila in range(N):
    for columna in range(M):
        if casillas[fila][columna]==2:
            destinox=fila
            destinoy=columna

distanciaTotal = 0
turno = 1
print(backtracking(N, M, casillas, movimientos, distMinima, posXInicial, posYInicial, turno, distanciaTotal,destinox,destinoy)
      )