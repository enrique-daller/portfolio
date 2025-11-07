def selectMinDistance(distances, visited):
    minDist = float('inf')
    bestItem = None

    for i in range(1, len(distances)):
        if not visited[i] and distances[i] < minDist:
            minDist = distances[i]
            bestItem = i
   # print(bestItem)
    return bestItem

def greedyDijkstra(origin, g):
    n = len(g)
    distances = [float('inf')] * n
    distances[origin] = 0

    visited = [False] * n
    visited[origin] = True
    print(visited)
    print(g[origin])
    for (start, end, weight) in g[origin]:
        distances[end] = weight

    #Bucle voraz
    #while not esSol() and candidates:
    for _ in range(2, n):
        nextNode = selectMinDistance(distances, visited)
        print(nextNode)
        visited[nextNode] = True
        for (start, end, weight) in g[nextNode]:
            distances[end] = min(distances[end], distances[start] + weight)

    return distances

#Dijkstra
g = [
    [],
    [(1,2,5), (1,4,3)],
    [(2,5,1)],
    [],
    [(4,2,1), (4,3,11), (4,5,6)],
    [(5,3,1)]
]
node = 1
sol = greedyDijkstra(node, g)
print(sol)
