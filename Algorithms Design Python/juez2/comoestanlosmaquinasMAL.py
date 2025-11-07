N,M= map(int,input().strip().split())

droides=[]
for _ in range(N):
    droides.append([])

for _ in range(M):
    s,e,w=map(int,input().strip().split())
    droides[s].append([s,e,w])
    droides[e].append([e,s,w])

C=int(input().strip())
objetivos=[]
for i in range(C):
    t=int(input().strip())
    objetivos.append(t)


def ordenarDroides(droides, N):
    ordenados=[]
    for droide in droides:
        for s,e,w in droide:
            ordenados.append([w,s,e])
    ordenados.sort(key=lambda x:x[0])
    return ordenados


def updateComponents(componentes, param, param1,caminos):

    for i in range(len(componentes)):
        if componentes[i]==param:
            componentes[i]=param1
            caminos[i].append(param1)






def droidesConexion(droides, N):
    droidesOrdenados=ordenarDroides(droides,N)
    componentes=[]
    caminos=[]
    for i in range(len(droidesOrdenados)):
        componentes.append(i)
        caminos.append([])

    costeTotal=0
    costesporDron=[0]*len(droidesOrdenados)


    i=0
    count = len(droides)-1
    while count >=0 and i<len(droidesOrdenados):
        weight,start,end=droidesOrdenados[i]
        if componentes[start]!=componentes[end]:

            costesporDron[start]+=weight
            costesporDron[end]+=weight



            costeTotal+=weight
            count-=1
            #print(caminos)
            updateComponents(componentes,componentes[start],componentes[end],caminos)
        i+=1
    print(costeTotal)
    print(caminos)
    print(costesporDron)
caminos,distancias=droidesConexion(droides,N)