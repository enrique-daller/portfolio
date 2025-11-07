N,M = map(int,input().strip().split())

puntos=[]
for _ in range(N):
    puntos.append([])

for _ in range(M):
    u,v,d = map(int,input().strip().split())
    puntos[u].append([u,v,d])
    puntos[v].append([v,u,d])

T=int(input())
objetivos=[]
for _ in range(T):
    s,e = map(int,input().strip().split())
    objetivos.append([s,e])

caminos=[]
for _ in range(T):
    caminos.append([])


def elegirMinimo(distancias, visited):
    distMinima=float('inf')
    mejorNodo=-1
    for i in range(len(distancias)):
        if not visited[i] and distancias[i]<distMinima:
            distMinima=distancias[i]
            mejorNodo=i
    return mejorNodo


def solucion(puntos,objetivo):
    NodoInicial=objetivo[0]
    end=objetivo[1]
    caminos=[float('inf')] * len(puntos)
    visited=[False] * len(puntos)
    distancias=[float('inf')] * len(puntos)

    visited[NodoInicial]=True
    caminos[NodoInicial] = NodoInicial
    distancias[NodoInicial] =0

    for start,end ,weight in puntos[NodoInicial]:
        distancias[end]=weight
        caminos[end] = [NodoInicial,end]

    for _ in range(2,len(puntos)):
        nextNode=elegirMinimo(distancias,visited)

        visited[nextNode] = True
        for start,end,weight in puntos[nextNode]:
            if distancias[start]+weight < distancias[end]:
                distancias[end] = weight + distancias[start]
                caminos[end] = caminos[start] + [end]
    return caminos





cont=0
conta=0
for objetivo in objetivos:
    caminoParcial=solucion(puntos,objetivo)
    caminos[cont].append(caminoParcial)
    cont+=1

contadorVisitas= [0] * len(puntos)

for camino in caminos:
    indice=objetivos[conta][1]
    #print(indice)
    #print(camino)
    conta+=1
    for i in camino[0][indice]:
        contadorVisitas[i]+=1

print(contadorVisitas)
