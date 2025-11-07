def getBestItem(candiates, data):
    bestItem = -1
    bestRatio = -1
    for c in candiates:
        ratio = int(data['coste'][c]) / int(data['dineroRecupera'][c])
        if ratio > bestRatio:
            bestRatio = ratio
            bestItem = c
    return bestItem


def isFeasible(data, bestItem, dineroResta):
    return (dineroResta - int(data['coste'][bestItem]) >= 0)


def greedyKnapsack(data, maximoInversion):
    candidates = set()
    n = len(data['coste'])
    for i in range(n):
        candidates.add(i)

    sol = [0] * n
    dineroResta = maximoInversion
    # freeWeight = data['maxWeight']
    isSol = False
    while not isSol and candidates:
        bestItem = getBestItem(candidates, data)
        candidates.remove(bestItem)
        if isFeasible(data, bestItem, dineroResta):
            sol[bestItem] = 1
            dineroResta -= int(data['coste'][bestItem])
        else:
            ratio = dineroResta / int(data['coste'][bestItem])
            sol[bestItem] = ratio
            isSol = True
    return sol


# knapsack

N, M = map(int, input().strip().split())

data = {'coste': [] * N, 'dineroRecupera': [] * N}

for _ in range(N):
    cos, din = map(str, input().strip().split())
    data['coste'].append(cos)
    data['dineroRecupera'].append(din)

sol = greedyKnapsack(data, M)
print(sol)

