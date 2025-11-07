def selectMinDistance(distances, visited):
    min = float('inf')
    bestItem = -1

    for i in range(len(distances)):
        if not visited[i] and distances[i] < min:
            min = distances[i]
            bestItem = i
    return bestItem


def letraSiguienteCorrecta(letraPrimerNodo, letraSiguienteNodo, caminoObligado):
    if (letraPrimerNodo not in caminoObligado or letraSiguienteNodo not in caminoObligado):
        return False
    else:
        posicionLetraPrimerNodo = caminoObligado.index(letraPrimerNodo)
        if posicionLetraPrimerNodo < len(caminoObligado) - 1:
            siguienteLetraNecesaria = caminoObligado[posicionLetraPrimerNodo + 1]
        else:
            siguienteLetraNecesaria = caminoObligado[0]

        if letraSiguienteNodo == siguienteLetraNecesaria:
            return True
        else:
            return False


def dijkstra(g, origin, letrasDeLosJuegos, caminoObligado):
    distances = [float('inf')] * len(g)
    precedencias = [-1] * len(g)
    visited = [False] * len(g)
    distances[origin] = 0
    visited[origin] = True
    for start, end, weight in g[origin]:
        letraPrimerNodo = letrasDeLosJuegos[start]
        letraSiguienteNodo = letrasDeLosJuegos[end]
        if (letraSiguienteCorrecta(letraPrimerNodo, letraSiguienteNodo, caminoObligado)):
            distances[end] = weight
            precedencias[end] = start
    for _ in range(1, len(g)):
        nextNode = selectMinDistance(distances, visited)
        visited[nextNode] = True
        for start, end, weight in g[nextNode]:
            letraPrimerNodo = letrasDeLosJuegos[start]
            letraSiguienteNodo = letrasDeLosJuegos[end]
            if (letraSiguienteCorrecta(letraPrimerNodo, letraSiguienteNodo, caminoObligado)):
                if (distances[start] + weight < distances[end]):
                    precedencias[end] = start
                distances[end] = min(distances[end], distances[start] + weight)
    return [distances, precedencias]


N, M, C = map(int, input().strip().split())
g = []
for i in range(N):
    fila = []
    g.append(fila)
for i in range(M):
    U, V, P = map(int, input().strip().split())
    g[U].append((U, V, P))
    g[V].append((V, U, P))
# print(g)


letrasDeLosJuegos = []
for i in range(N):
    cadena = input().strip().split()

    letrasDeLosJuegos.append(cadena[1])
   # print(letrasDeLosJuegos)


for i in range(C):
    cadena = input().strip().split()
    caminoSeguir = []
    for j in range(len(cadena)):
        caminoSeguir.append(cadena[j])
    S = int(caminoSeguir[0])
    E = int(caminoSeguir[1])
    caminoObligado = caminoSeguir[2]
    [distancias, precedencias] = dijkstra(g, S, letrasDeLosJuegos, caminoObligado)
    camino = []
    camino.insert(0, E)
    i = E
    while i != S and i != -1:
        camino.insert(0, precedencias[i])
        i = precedencias[i]

    if (i == -1):
        print("No se puede llegar")
    else:
        print(*camino)
