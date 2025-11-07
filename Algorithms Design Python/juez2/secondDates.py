def getBestCandidate(data, candidates):
    bestCandidate = -1
    bestAge = float('inf')
    for i in candidates:
        print(data['age'][i])
        if data['age'][i] < bestAge:
            bestCandidate = i
            bestAge = data['age'][i]
    return bestCandidate


def isFeasible(bestCandidate, candidates, n):
    return n > 0


def secondDates(data, n):
    n = len(data['name'])
    candidates = set()
    for i in range(n):
        candidates.add(i)
    young = []
    old = []
    while candidates:
        bestCandidate = getBestCandidate(data, candidates)
        candidates.remove(bestCandidate)
        if isFeasible(bestCandidate, candidates, n):
            young.append(data['name'][bestCandidate])
            n -= 1
        else:
            old.append(data['name'][bestCandidate])
    print(*young)
    print(*old)


num, gr = map(int, input().strip().split())
data = {}
data['name'] = [] * num
data['age'] = [] * num

for _ in range(num):
    c, a = map(str, input().strip().split())
    data['name'].append(c)
    data['age'].append(int(a))

l = num - gr
if l > gr:
    secondDates(data, gr)
else:
    secondDates(data, l)
