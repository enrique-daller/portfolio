N, M, C = map(int, input().strip().split())

canales = []
for _ in range(N):
    canales.append([])

for _ in range(M):
    s, e, w = map(int, input().strip().split())
    canales[s].append([s, e, w])
    canales[e].append([e, s, w])
objetivos = []
for _ in range(C):
    P = int(input())
    objetivos.append(P)


def sortCanales(canales):
    ordenados = []
    for canal in canales:
        for s, e, w in canal:
            ordenados.append([w, s, e])
    ordenados.sort(key=lambda x: x[0])
    return ordenados


def updateComponents(componentes, param, param1):
    for i in range(len(componentes)):
        if componentes[i] == param:
            componentes[i] = param1


def solucionar(canales, N):
    componentes = []
    costomax = 0
    maxIndice = []
    for i in range(N):
        componentes.append(i)
    canalesSort = sortCanales(canales)

    numeroTotalCanales = 0
    costoTotal = 0
    canales = [0] * len(canalesSort)
    costes = [0] * len(canalesSort)
    i = 0
    count = len(componentes)
    while i < len(canalesSort) and count > 0:
        weight, start, end = canalesSort[i]
        if componentes[start] != componentes[end]:
            costoTotal += weight
            costes[i] += weight
            numeroTotalCanales += 1
            count -= 1
            canales[start] += 1
            canales[end] += 1
            if weight > costomax:
                costomax = weight
                maxIndice = [start, end]

            updateComponents(componentes, componentes[start], componentes[end])
        i += 1
    # print(canales)
    return costoTotal, costes, numeroTotalCanales, canales, costomax, maxIndice


costoTotal, costes, numeroTotalCanales, numeroCanales, costoMaximo, maxIndice = solucionar(canales, N)
print(numeroTotalCanales, costoTotal)
print(*maxIndice, costoMaximo)

for objetivo in objetivos:
    print(str(objetivo) + ": " + str(numeroCanales[objetivo]))
