import math
def getBestItem(candiates, data):
    bestItem = -1
    bestRatio = -1

    for c in candiates:
        ratio = int(data['puntuacion'][c]) / int(data['duracion'][c])
        if ratio > bestRatio:
            bestRatio = ratio
            bestItem = c
    return bestItem


def isFeasible(data, bestItem, dineroResta):
    return (dineroResta - int(data['duracion'][bestItem]) >= 0)


def vikingos(data, tMaximo):
    candidates = set()
    indicesFinales = []

    n = len(data['nombre'])
    for i in range(n):
        candidates.add(i)

    sol = [0] * n

    dineroResta = tMaximo
    beneficio = 0
    solucionFinal = []

    # freeWeight = data['maxWeight']
    isSol = False
    while not isSol and candidates:
        bestItem = getBestItem(candidates, data)
        candidates.remove(bestItem)
        if isFeasible(data, bestItem, dineroResta):
            sol[bestItem] = 1
            dineroResta -= int(data['duracion'][bestItem])
            beneficio += int(data['puntuacion'][bestItem])
            indicesFinales.append(bestItem)
            solucionFinal.append(data['nombre'][bestItem])
        else:
            ratio = dineroResta / int(data['duracion'][bestItem])
            sol[bestItem] = ratio
            isSol = True
            beneficio += int(data['puntuacion'][bestItem]) * ratio
            if dineroResta > 0:
                indicesFinales.append(bestItem)
                solucionFinal.append(data['nombre'][bestItem])
            # print(indicesFinales)
            # print('hola')
    beneficioRedondeado = round(beneficio)
    # print(beneficioRedondeado)

    indicesFinales.sort()
    #print(indicesFinales)
    for i in indicesFinales:
        print(data['nombre'][i])
    #print(*solucionFinal, sep='\n')
    print(math.floor(beneficio))
    # return sol, beneficioRedondeado, indicesFinales


# knapsack

N, T = map(int, input().strip().split())

data = {'nombre': [] * N, 'puntuacion': [] * N, 'duracion': [] * N}

for _ in range(N):
    nom, punt, dur = map(str, input().strip().split())
    data['nombre'].append(nom)
    data['puntuacion'].append(punt)
    data['duracion'].append(dur)
# sol, beneficio, indicesFinales =
vikingos(data, T)
# print(*sol)
# indicesFinales.sort()
# print(*indicesFinales)
# print(beneficio)
