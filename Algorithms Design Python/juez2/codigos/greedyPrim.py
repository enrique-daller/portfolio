from random import randint

def selectMin(visited, candidates):
    vertex = None
    weight = float('inf')
    for i in range(1, len(candidates)):
        if not visited[i] and candidates[i] < weight:
            vertex = i
            weight = candidates[i]
    return (vertex, weight)



def greedyPrim(g):
    n = len(g)
    candidates = [float('inf')] * n
    initial = randint(1, n - 1)
    print(initial)
    for (start, end, weight) in g[initial]:
        candidates[end] = weight


    sol = 0
    visited = [False] * n
    visited[initial] = True
    #bucle voraz
    for _ in range(2, n):
        (nextVertex, cost) = selectMin(visited, candidates)
        visited[nextVertex] = True

        print(nextVertex)
        print(candidates)
        sol += cost
        for (start, end, weight) in g[nextVertex]:
            if not visited[end]:
                candidates[end] = min(weight, candidates[end])
    return sol

#greedyPrim


g = [
    [],
    [(1,3,1), (1,4,2), (1,7,6)],  #adyacentes del nodo1
    [(2,5,2), (2,6,4), (2,7,7)],
    [(3,1,1), (3,4,3), (3,7,5)],
    [(4,1,2),(4,3,3), (4,5,1), (4,6,9)],
    [(5,2,2), (5,4,1), (5,7,8)],
    [(6,2,4), (6,4,9)],
    [(7,1,6), (7,2,7), (7,3,5), (7,5,8)]
]

sol = greedyPrim(g)
print(sol)