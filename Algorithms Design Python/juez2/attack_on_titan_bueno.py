N,M= map(int,input().strip().split())
puestos=[]

for _ in range(N):
    puestos.append([])
for _ in range(M):
    s,e,w=map(int,input().strip().split())
    puestos[s].append([s,e,w])
    puestos[e].append([e,s,w])


def ordenarPuestos(puestos, N):
    puestosOrd=[]
    for ristra in puestos:
        for s,e,w in ristra:
            puestosOrd.append([w,s,e])
    puestosOrd.sort(key=lambda x:x[0])
    return puestosOrd


def updateCom(componentes, param, param1):
    for i in range(len(componentes)):
        if componentes[i]==param:
            componentes[i]=param1


def calculaPuestos(puestos, N):
    componentes=[]
    for i in range(N):
        componentes.append(i)
    soltotal=0
    i=0
    count=len(puestos)-1

    puestosOrdenador=ordenarPuestos(puestos,N)

    while i<len(puestosOrdenador) and count>=0:
        w,s,e = puestosOrdenador[i]
        if componentes[s]!=componentes[e]:
            soltotal+=w
            updateCom(componentes,componentes[s],componentes[e])
            count-=1
        i+=1


    if soltotal % 5 == 0:
        res = soltotal // 5
    else:
        res = soltotal // 5 + 1
    return res


print(calculaPuestos(puestos,N))