N, M, P = map(int, input().strip().split())

puntos = []
for _ in range(N):
    puntos.append([])

for _ in range(M):
    s, e, w = map(int, input().strip().split())
    puntos[s].append([s, e, w])
    puntos[e].append([e, s, w])


def seleccionarMinimo(distancias, visitado, puntos):
    minimaDistancia = float('inf')
    mejorPunto = -1
    for i in range(len(distancias)):
        if not visitado[i] and distancias[i] < minimaDistancia:
            minimaDistancia = distancias[i]
            mejorPunto = i
    return mejorPunto


def solucion(puntos, posInicial, numeroPuntos):
    # array de caminos y luego ver que camino tiene mas puntos con un .lenght???
    # retornar distancias tambien. no hace falta ordenar por menor  a mayot

    distances = [float('inf')] * numeroPuntos
    visitado = [False] * numeroPuntos
    caminos = [float('inf')] * numeroPuntos

    visitado[posInicial] = True
    distances[posInicial] = 0
    caminos[posInicial] = [posInicial]

    for start, end, weight in puntos[posInicial]:
        distances[end] = weight
        caminos[end] = [start] + [end]

    for _ in range(2, numeroPuntos):
        nextVertex = seleccionarMinimo(distances, visitado, puntos)
        visitado[nextVertex] = True
        for start, end, weight in puntos[nextVertex]:
            if distances[start] + weight < distances[end]:
                distances[end] = distances[start] + weight
                caminos[end] = caminos[start] + [end]

    return caminos, distances


caminos, distancias = solucion(puntos, P, N)
maximoTaman = 0
mejor = []
mejorDist = 0
cont = 0
for camino in caminos:
    if len(camino) > maximoTaman:
        maximoTaman = len(camino)
        mejor = camino

        mejorDist = distancias[cont]
    cont += 1


mejor.remove(P)
print(*mejor)

print(mejorDist)
