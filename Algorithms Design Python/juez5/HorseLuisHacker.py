def esSolucion(lastItem, p):
    return lastItem == p


def hayObjeto(lastItem, mapa, k):
    fila = k // m
    columna = k % m
    return mapa[fila][columna] == lastItem + 1


def esFactible(visitados, n, mapa, k, lastItem, p):
    fila = k // m
    columna = k % m
    return k > 0 and k < (n * m) and mapa[fila][columna] <= p and (
            mapa[fila][columna] == 0 or mapa[fila][columna] == lastItem + 1) and not visitados[k]


def  VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k):
    fila = k // m
    columna = k % m

    if esSolucion(lastItem, p):
        soluciones.append(contador)
        return soluciones
    else:
        if k % m != m - 1:
            if esFactible(visitados, n, mapa, k + 1, lastItem, p):
                visitados[k + 1] = True
                if hayObjeto(lastItem, mapa, k + 1):
                    lastItem += 1
                    contador += 1
                    soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k + 1)
                    contador -= 1
                    lastItem -= 1
                else:
                    contador += 1
                    soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k + 1)
                    contador -= 1
                visitados[k + 1] = False
        if k % m != 0:
            if esFactible(visitados, n, mapa, k - 1, lastItem, p):
                visitados[k - 1] = True
                if hayObjeto(lastItem, mapa, k - 1):
                    lastItem += 1
                    contador += 1
                    soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k - 1)
                    contador -= 1
                    lastItem -= 1
                else:
                    contador += 1
                    soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k - 1)
                    contador -= 1
                visitados[k - 1] = False
        if esFactible(visitados, n, mapa, k + m, lastItem, p):
            visitados[k + m] = True
            if hayObjeto(lastItem, mapa, k + m):
                lastItem += 1
                contador += 1
                soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k + m)
                contador -= 1
                lastItem -= 1
            else:
                contador += 1
                soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k + m)
                contador -= 1
            visitados[k + m] = False
        if esFactible(visitados, n, mapa, k - m, lastItem, p):
            visitados[k - m] = True
            if hayObjeto(lastItem, mapa, k - m):
                lastItem += 1
                contador += 1
                soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k - m)
                contador -= 1
                lastItem -= 1
            else:
                contador += 1
                soluciones = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k - m)
                contador -= 1
            visitados[k - m] = False
    return soluciones


n, m, p = map(int, input().strip().split())
mapa = []
for i in range(n):
    mapa.append(list(map(int, input().strip().split())))
k = 0

limite = False
contador = 1
soluciones = []
lastItem = 0
visitados = [False] * n * m
visitados[0] = True
test = VAhorseluis(visitados, n, m, p, mapa, lastItem, soluciones, contador, k)
print(min(test))
print(test)
