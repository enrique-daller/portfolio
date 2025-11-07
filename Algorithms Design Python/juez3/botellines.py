def botellines(candidates, s, e):
    # We use Dijkstra here. From s, get the minimum distance to e
    sol, path = dijkstra(candidates, s, e)
    print(sol)
    path.reverse()
    print(str(path).replace("[", "").replace("]", "").replace(",", ""))


def  selectMinDistance(distances, visited):
    minDist = float('inf')
    bestItem = 0
    for i in range(1, len(distances)):
        if not visited[i] and distances[i] < minDist:
            minDist = distances[i]
            bestItem = i
    return bestItem


def dijkstra(g, origin, dest):
    n = len(g)
    distances = [float('inf')] * n
    visited = [False] * n
    prev = [-1] * n
    distances[origin] = 0
    visited[origin] = True

    # Start visiting the graph
    for start, end, weight in g[origin]:
        distances[end] = weight
        prev[end] = start
    for i in range(0, len(g)):  # Greedy loop
        for start, end, weight in g[i]:
            if end != origin and prev[end] == -1:
                prev[end] = start
        nextNode = selectMinDistance(distances, visited)
        visited[nextNode] = True
        for start, end, weight in g[nextNode]:
            if distances[end] > distances[start] + weight:
                prev[end] = start
             
    node = dest
    path = []
    # visit the nodes back and retrieve the path
    while node != origin:
        path.append(node)
        node = prev[node]
    path.append(origin)
    return distances[dest], path


bottles = []
n, m = map(int, input().strip().split())
for _ in range(n):
    bottles.append([])

for _ in range(m):
    c1, c2, d = map(int, input().strip().split())
    bottles[c1].append([c1, c2, d])
    bottles[c2].append([c2, c1, d])

s, e = map(int, input().strip().split())

botellines(bottles, s, e)
