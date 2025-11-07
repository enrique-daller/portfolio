def esSolucion(n, k, visitado, tablero):
    if k == (n * n) - 1:
        es = True
        aux = 0
        fila = aux // len(tablero)
        columna = aux % len(tablero)
        while es and aux < len(visitado):
            fila = aux // len(tablero)
            columna = aux % len(tablero)
            if visitado[aux] == False and tablero[fila][columna] == 0:
                es = False
            aux += 1
        return es
    else:
        return False


def esFactible(n, k, visitado, tablero):
    fila = k // len(tablero)
    columna = k % len(tablero)
    return k > 0 and k < (n * n) and tablero[fila][columna] == 0 and visitado[k] == False


def  VAfindaway(n, k, visitado, tablero):
    global limite
    if not limite:
        if esSolucion(n, k, visitado, tablero):
            print("SI")
            limite = True
        else:
            if k % len(tablero) != n - 1:
                if esFactible(n, k + 1, visitado, tablero):
                    visitado[k + 1] = True
                    VAfindaway(n, k + 1, visitado, tablero)
                    visitado[k + 1] = False
            if k % len(tablero) != 0:
                if esFactible(n, k - 1, visitado, tablero):
                    visitado[k - 1] = True
                    VAfindaway(n, k - 1, visitado, tablero)
                    visitado[k - 1] = False
            if esFactible(n, k + n, visitado, tablero):
                visitado[k + n] = True
                VAfindaway(n, k + n, visitado, tablero)
                visitado[k + n] = False
            if esFactible(n, k - n, visitado, tablero):
                visitado[k - n] = True
                VAfindaway(n, k - n, visitado, tablero)
                visitado[k - n] = False


n = int(input())
tablero = []
k = 0
visitado = [False] * (n * n)
for _ in range(n):
    tablero.append(list(map(int, input().strip().split())))
limite = False
visitado[0] = True
answer = VAfindaway(n, k, visitado, tablero)
if not limite:
    print("NO")
