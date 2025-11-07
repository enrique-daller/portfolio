numNodos,conexiones = map(int,input().strip().split())

grafo = []
for _ in range(numNodos+1): #sumamos uno para empezar en 1
   grafo.append([])
for _ in range(conexiones):
    origen,destino,peso = list(map(int,input().strip().split()))
    grafo[origen].append((origen,destino, peso))
    grafo[destino].append((destino,origen,peso))
numJugDisparados,distanciaMax =  map(int,input().strip().split())
jugadoresObjetivo = []
#print(grafo)


for i in range(numJugDisparados):
    jugadoresObjetivo.append(int(input()))


def selectMinDistance(distances, visited):
    minDist = float('inf')
    bestItem = 0
    for i in range(1, len(distances)):
        if not visited[i] and distances[i] < minDist:
            minDist = distances[i]
            bestItem = i
    return bestItem

def dijkstra(g, nodoInicial):
    n = len(g)
    distances = [float('inf')] * n
    precedencia = [float('inf')] * n
    visited = [False] * n
    caminos = [float('inf')] * n

    distances[nodoInicial] = 0
    precedencia[nodoInicial] = nodoInicial
    visited[nodoInicial] = True

    for start, end, weight in g[nodoInicial]:
        distances[end] = weight
        precedencia[end] = nodoInicial
        caminos[end] = [nodoInicial,end]
    for _ in range(2, len(g)): #Bucle voraz
        #print(distanciaMax)
        nextNode = selectMinDistance(distances, visited)
        #print(nextNode)
        visited[nextNode] = True
        for start, end, weight in g[nextNode]:
            if distances[start] + weight < distances[end]:
                distances[end] = distances[start] + weight
                caminos[end] = caminos[start] + [end]
    return distances,caminos

distancias,caminos = dijkstra(grafo,1)
print(distancias,caminos)
for jug in jugadoresObjetivo:
    caminoFinal = []
    sePasa = False
    cont=1
    nodo=0
    while not sePasa and nodo!=jug :
        nodo = caminos[jug][cont]
        if distancias[nodo]<distanciaMax:
            caminoFinal.append(caminos[jug][cont])
        else:
            sePasa=True
        cont+=1
    caminoFinal.reverse()
    for i in caminoFinal:
        print(i,end=" ")
    print("")
