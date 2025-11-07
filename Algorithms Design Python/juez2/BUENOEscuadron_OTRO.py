import math

N, M = map(int, input().strip().split())  # numero de armas disponibles y peso maximo x jugador.

armasCortas = []  # donde se almacenaran las armas
armasMedias=[]
armasLargas=[]
for _ in range(N):
    S, P, W, sr, mr, lr = map(str, input().strip().split())  # recojo por teclado la info del arma
    if sr=="1":
        armasCortas.append([S, int(P), int(W), int(sr), int(mr), int(lr)])
    if mr=="1":
        armasMedias.append([S, int(P), int(W), int(sr), int(mr), int(lr)])
    if lr=="1":
        armasLargas.append([S, int(P), int(W), int(sr), int(mr), int(lr)])

potencialTotal = 0  # ire sumando el potencial que devuelva cada tipo de arma aquí.

def elegirArmas(armas, N, pesoMaximo, indice):
    esSol = False
    armasElegidas = []
    pesoRestante = pesoMaximo
    benefTotal = 0

    if indice==0: armas.sort(key=lambda x:x[1]/x[2],reverse=True)
    if indice==1: armas.sort(key=lambda x:x[1]/x[2],reverse=True)
    if indice==2: armas.sort(key=lambda x:x[1]/x[2],reverse=True)
    i=0
    while(i<len(armas)):
        if pesoRestante-armas[i][2] >=0:
            armasElegidas.append(armas[i][0])
            benefTotal+=armas[i][1]
            pesoRestante-=armas[i][2]
        else:
            armasElegidas.append(armas[i][0])
            benefTotal+=(pesoRestante*armas[i][1])/armas[i][2]
            break
        i+=1


    if indice == 0:
        print("Corta Distancia:")
        for arma in armasElegidas:
            print(arma)
    if indice == 1:
        print("Media Distancia:")
        for arma in armasElegidas:
            print(arma)
    if indice == 2:
        print("LARGA Distancia:")
        for arma in armasElegidas:
            print(arma)
    return benefTotal

indice=0
for indice in range(3):
    if indice==0:
        potencial = elegirArmas(armasCortas, N, M, indice)
    if indice==1:
        potencial = elegirArmas(armasMedias, N, M, indice)
    if indice==2:
        potencial = elegirArmas(armasLargas, N, M, indice)

    potencialTotal += potencial

print(math.floor(potencialTotal))
