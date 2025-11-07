def getBestItem(candiates, data):
    bestItem = -1
    bestRatio = -1
    for c in candiates:
        ratio = int(data['dineroRecupera'][c]) / int(data['coste'][c])
        if ratio > bestRatio:
            bestRatio = ratio
            bestItem = c
    return bestItem


def isFeasible(data, bestItem, dineroResta):
    return (dineroResta - int(data['coste'][bestItem]) >= 0)


def greedyKnapsack(data, maximoInversion):
    candidates = set()
    indicesFinales = []


    n = len(data['coste'])
    for i in range(n):
        candidates.add(i)

    sol = [0] * n
    beneficio = 0
    dineroResta = maximoInversion
    beneficio = 0
    # freeWeight = data['maxWeight']
    isSol = False
    while not isSol and candidates:
        bestItem = getBestItem(candidates, data)
        candidates.remove(bestItem)
        if isFeasible(data, bestItem, dineroResta):
            sol[bestItem] = 1
            dineroResta -= int(data['coste'][bestItem])
            beneficio += int(data['dineroRecupera'][bestItem])
            indicesFinales.append(bestItem)
        else:
            ratio = dineroResta / int(data['coste'][bestItem])
            sol[bestItem] = ratio
            isSol = True
            beneficio += int(data['dineroRecupera'][bestItem]) * ratio
            indicesFinales.append(bestItem)
            #print(indicesFinales)
            #print('hola')
    #beneficioRedondeado = round(beneficio)
    #print(beneficioRedondeado)
    #print(indicesFinales.sort())
    indicesFinales.sort()
    print(*indicesFinales)
    print(round(beneficio))
    #return sol, beneficioRedondeado, indicesFinales


# knapsack

N, M = map(int, input().strip().split())

data = {'coste': [] * N, 'dineroRecupera': [] * N}

for _ in range(N):
    cos, din = map(str, input().strip().split())
    data['coste'].append(cos)
    data['dineroRecupera'].append(din)

#sol, beneficio, indicesFinales =
greedyKnapsack(data, M)
#print(*sol)
#indicesFinales.sort()
#print(*indicesFinales)
#print(beneficio)

