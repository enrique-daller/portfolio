N,M,C = map(int,input().strip().split())
nodos=[]

for _ in range(N):
    nodos.append([])
for _ in range(M):
    p1,p2,D=list(map(int,input().strip().split()))
    nodos[p1].append([p1,p2,D])
    nodos[p2].append([p2,p1,D])

saber=[]
for _ in range(C):
    P=int(input())
    saber.append(P)


def ordenarnodos(nodos, numeroNodos):
    candidates=[]
    for nodo in nodos:
        for (start,end,weight) in nodo:
            candidates.append([weight,start,end])
    candidates.sort()
    return candidates


def updateComp(componets, newId, oldId):
    for i in range(1, len(componets)):
        if componets[i] == oldId:
            componets[i] = newId


def krusktal(nodos, numeroNodos, numeroCanales, saber):
    ordenados=ordenarnodos(nodos,numeroNodos)
    candidates=[]
    pesos=[]
    conexiones=[]

    for i in range(numeroNodos):
        candidates.append(i)
        conexiones.append([])
        #pesos.append([])
    coste=0
    numComp=numeroNodos -1
    i=0
    masCaro=[0,0,0]


    numCanales=0
    while numComp > 0 and i<len(ordenados):
        (weight,start,end) = ordenados[i]
        if candidates[start] != candidates[end]:
            numComp-=1
            numCanales+=1
            coste+=weight
            if weight > masCaro[2]:
                masCaro[0]=start
                masCaro[1]=end
                masCaro[2]=weight
            pesos.append(weight)
            conexiones[start].append(i)
            conexiones[end].append(i)
            updateComp(candidates,candidates[start],candidates[end])
        i+=1
    print(numCanales,end=" ")
    print(coste)
    print(*masCaro)
    #print(conexiones)
    for i in saber:
        print(i,end=" ")
        print(":",end=" ")
        print(len(conexiones[i]))
krusktal(nodos,N,M,saber)