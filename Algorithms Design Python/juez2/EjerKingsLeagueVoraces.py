import math

numPresis,NumJug,DineroMaximo= map(int,input().strip().split())

jugadores=[]
presidentes=[]

for _ in range (numPresis):
    presi=str(input())
    presidentes.append(presi)

for _ in range(NumJug):
    jugador=list(map(str,input().strip().split()))
    jugadores.append(jugador)


def elegirMejor(candidates, cont, jugadores):
    mejorRatio=-1
    mejorCandidato=-1

    for i in candidates:
        ratio= float(jugadores[i][cont]) / float(jugadores[i][1])
        if ratio >mejorRatio:
            mejorRatio=ratio
            mejorCandidato=i
    return mejorCandidato


def feasible(mejor, jugadores, dineroResta):
    return mejor >=0 and (dineroResta- float(jugadores[mejor][1]) >=0)



def solucion(presidente, jugadores, dinMaximo,cont):
    beneficio=0
    sol=[]
    esSol=False
    dineroResta=dinMaximo
    candidates=set()
    for i in range(len(jugadores)):
        candidates.add(i)

    while candidates and not esSol:
        mejor=elegirMejor(candidates,cont,jugadores)
        if feasible(mejor,jugadores,dineroResta):
            sol.append(jugadores[mejor][0])
            dineroResta-=float(jugadores[mejor][1])
            candidates.remove(mejor)
            beneficio+=float(jugadores[mejor][cont])
        else:
            esSol=True
            sol.append(jugadores[mejor][0])
            beneficio+=(dineroResta*float(jugadores[mejor][cont])) / float(jugadores[mejor][1])
    beneficio=math.ceil(beneficio)
    sol=sorted(sol)
    return sol,beneficio




cont=2
for presi in presidentes:
    sol,ben= solucion(presi,jugadores,DineroMaximo,cont)
    cont+=1
    for i in sol:

        for jugador in jugadores:
           if i == jugador[0]:
               jugadores.remove(jugador)


    print(presi + ":" + str(ben))
    for solu in sol:
        print(solu)
