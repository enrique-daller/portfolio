N,M,B = map(int,input().strip().split())

garajes=[]
for _ in range(N):
    garajes.append([])

for _ in range(M):
    s,e,w=map(int,input().strip().split())
    garajes[s].append([s,e,w])
    garajes[e].append([e,s,w])


def elegirSiguiente(distancias, visitado, garajes):
    mejordist=float('inf')
    nejor=-1
    for i in range(len(distancias)):
        if distancias[i] < mejordist and visitado[i]==False:
            mejordist=distancias[i]
            mejor=i
    return mejor


def encuentraCosas(garajes, N):
    visitado=[False]*N
    caminos=[float('inf')]*N
    distancias=[float('inf')]*N

    visitado[0]=True

    for start,end,weight in garajes[0]:
        distancias[end]=weight
        caminos[end]=[end]

    for i in range(1,N):
        siguiente=elegirSiguiente(distancias,visitado,garajes)
        visitado[siguiente]=True
        for start,end,weight in garajes[siguiente]:
            if distancias[start] +weight < distancias[end]:
                distancias[end]=distancias[start]+weight
                caminos[end]=caminos[start]+[end]


    return caminos,distancias



caminos,distancias=encuentraCosas(garajes,N)
caminosSinAgotarBateria=0
caminosPosibles=[]
for i in range(1,N):
    if distancias[i]<=B:
        caminosSinAgotarBateria+=1
        caminosPosibles.append(caminos[i])

maximosGarajes=0
caminoElegido=[]
#print(caminosPosibles)

for camino in caminosPosibles:

    #if maximosGarajes==0:
       # maximosGarajes=0
    #else:

    if len(camino) > maximosGarajes:
        maximosGarajes=len(camino)
        caminoElegido=camino
       # if camino[len(camino)-1] > maximosGarajes[len(maximosGarajes)-1]:
        #    maximosGarajes=camino

    if len(camino)==maximosGarajes:

        if camino[len(camino)-1] > caminoElegido[len(caminoElegido)-1]:
            maximosGarajes=len(camino)
            caminoElegido=camino


print(caminosSinAgotarBateria)
print(*caminoElegido)

