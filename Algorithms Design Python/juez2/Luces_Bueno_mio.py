N = int(input())

concursantes = []
parejas = []

for _ in range(N):
    parejas.append([])
for cont in range(N):
    C = str(input())
    tiempoMaximo = int(input())
    numeroParejas = int(input())
    concursantes.append([tiempoMaximo, numeroParejas, C])
    temp = 0

    for _ in range(numeroParejas):
        o, b, i, k, t = map(str, input().strip().split())
        parejas[cont].append([o, int(b), int(i), int(k), int(t)])


def selectMejor(candidates, concursante, cualidad, parejas):
    mejorRatio = -1
    mejor = -1
    for i in candidates:
        if (cualidad == 'kindness'):

            ratio = float(parejas[i][3]) / float(parejas[i][4])
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i
        if (cualidad == 'beauty'):

            ratio = float(parejas[i][1]) / float(parejas[i][4])
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i
        if (cualidad == 'intelligence'):

            ratio = float(parejas[i][2]) / float(parejas[i][4])
            if ratio > mejorRatio:
                mejorRatio = ratio
                mejor = i

    if (cualidad == 'kindness'):
        return mejor, parejas[mejor][3]
    if (cualidad == 'beauty'):
        return mejor, parejas[mejor][1]
    if (cualidad == 'intelligence'):
        return mejor, parejas[mejor][2]


def feasible(mejor, parejas, tiempoResta):
    return mejor >= 0 and tiempoResta - parejas[mejor][4] >= 0


def parejasBusca(concursante, parejas):
    esSol = False
    beneficioMaximo = 0
    candidates = set()
    for i in range(len(parejas)):
        candidates.add(i)
    tiempoRestante = concursante[0]
    sol = []

    cualidad = concursante[2]

    while not esSol and candidates:
        mejor, beneficio = selectMejor(candidates, concursante, cualidad, parejas)

        candidates.remove(mejor)
        if feasible(mejor, parejas, tiempoRestante):

            sol.append(parejas[mejor][0])
            beneficioMaximo += beneficio
            tiempoRestante -= parejas[mejor][4]
        else:
            sol.append(parejas[mejor][0])
            esSol = True
            beneficioMaximo += (tiempoRestante * beneficio) / parejas[mejor][4]

    print(*sol)
    print(round(beneficioMaximo, 2))
    return candidates


oo = 0
candidates = set()
for pareja in parejas:
    parejasBusca(concursantes[oo], pareja)
    oo += 1
