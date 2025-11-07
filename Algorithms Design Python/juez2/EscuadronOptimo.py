import math
def encuentraMejor(candidatos, armas, N, ids):

    mejor = 0
    mejorRatio = 0

    for i in candidatos:


        if ids == 0:
            ratio = (armas[i][1] / armas[i][2])
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i

        elif ids == 1:
            ratio = armas[i][1] / armas[i][2]
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i


        elif ids == 2:
            ratio = armas[i][1] / armas[i][2]
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i


    return mejor,ratio


def seleccionDeArmas(numeroArmas, pesoMaximo, conjuntoarmas,id):

        sol = []
        candidatos = set()
        pesoRestante = pesoMaximo
        potencial=0

        peso = 0
        esSol = False
        for indice in range(len(conjuntoarmas)):
            candidatos.add(indice)


        while candidatos and not esSol:
            mejor,r = encuentraMejor(candidatos, conjuntoarmas, N,id)
            sol.append(conjuntoarmas[mejor][0])
            candidatos.remove(mejor)
            potencial += conjuntoarmas[mejor][1]
            pesoRestante -= conjuntoarmas[mejor][2]
            if (pesoRestante < 0):

                potencial-=conjuntoarmas[mejor][1]
                pesoRestante+=conjuntoarmas[mejor][2]
                ratio= pesoRestante / conjuntoarmas[mejor][2]

                potencial+= conjuntoarmas[mejor][1]*ratio

                esSol = True
            if pesoRestante == 0:
                print("0")
                esSol = True

        return sol,round(potencial,1)



N, M = map(int, input().strip().split())

armasCortas = []
armasLargas = []
armasMedias = []
for _ in range(N):
    S, P, W, c, m, l = list(map(str, input().strip().split()))
    if c == "1":
        armasCortas.append((S, int(P), int(W), int(c), int(m), int(l)))

    if m == "1":
        armasMedias.append((S, int(P), int(W), int(c), int(m), int(l)))
    if l == "1":
        armasLargas.append((S, int(P), int(W), int(c), int(m), int(l)))

resultadoPotencia=0


a,b=seleccionDeArmas(N,M,armasCortas,0)
resultadoPotencia+=b
print("Corta Distancia:")
print(*a,sep="\n")

a,b=(seleccionDeArmas(N,M,armasMedias,1))
resultadoPotencia+=b
print("Media Distancia:")
print(*a,sep="\n")

a,b=(seleccionDeArmas(N,M,armasLargas,2))
resultadoPotencia+=b
print("Larga Distancia:")
print(*a,sep="\n")

print(math.floor(resultadoPotencia))