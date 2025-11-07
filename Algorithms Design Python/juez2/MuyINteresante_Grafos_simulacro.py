N,M= map(int,input().strip().split())
pueblos={}
components={}



for _ in range(M):
    a,b,k=map(str,input().strip().split())
    if a not in pueblos:
        pueblos[a]=[]
        pueblos[a].append([a,b,int(k)])
        components[a]=[]
        components[a].append(a)


    else:
        pueblos[a].append([a,b,int(k)])
        #components[a].append(a)

    if b not in pueblos:
        pueblos[b]=[]
        pueblos[b].append([b,a,int(k)])
        components[b]=[]
        components[b].append(b)
    else:
        pueblos[b].append([b,a,int(k)])
        #components[b].append(b)


def updateComponents(components, param, param1):
    for ciudad, a in components.items():
        if components[ciudad]==param:
            components[ciudad]=param1


def solucion(pueblos, numeroPueblos, numeroConexiones,componentes):
    costoTotal=0
    sol=[]
    candidates=[]
    print(pueblos)
    print(pueblos.items())
    print(pueblos.values())
    print(componentes)
    for pueblo,conexiones in pueblos.items():
        for s,e,w in conexiones:
            candidates.append([w,s,e])

    candidates.sort()
    i=0
    count = len(components)
    while count >1 and i<len(candidates):
        (w,s,e) = candidates[i]
        if components[s] != components[e]:
            costoTotal+=w
            sol.append([s + " -" +e])
            count-=1
            updateComponents(components,components[s],components[e])
        i+=1
    print(costoTotal)

    sol=sorted(sol)
    for sol1 in sol:
        print(*sol1)

solucion(pueblos,N,M,components)
