def getBestItem(candiates, data):
    bestItem = -1
    bestRatio = -1
    for c in candiates:
        ratio = data['profit'][c]/data['weight'][c]
        if ratio > bestRatio:
            bestRatio = ratio
            bestItem = c
    return bestItem

def isFeasible(data, bestItem, freeWeight):
    return (freeWeight - data['weight'][bestItem] >= 0)

def greedyKnapsack(data):
    candidates = set()
    n = len(data['profit'])
    for i in range(n):
        candidates.add(i)

    sol = [0] * n

    freeWeight = data['maxWeight']
    isSol = False
    while not isSol and candidates:
        bestItem = getBestItem(candidates, data)
        candidates.remove(bestItem)
        if isFeasible(data, bestItem, freeWeight):
            sol[bestItem] = 1.0
            freeWeight -= data['weight'][bestItem]
        else:
            ratio = freeWeight/data['weight'][bestItem]
            sol[bestItem] = ratio
            isSol = True
    return  sol


#knapsack

data = {}
data['profit'] = [20, 30, 66, 40, 60]
data['weight'] = [10, 20, 30, 40, 50]
data['maxWeight'] = 100

sol = greedyKnapsack(data)
print(sol)