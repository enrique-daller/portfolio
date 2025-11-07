def edsger(candidates, s, max):
    # We use Dijkstra here. From s, get the minimum distance to e
    path = dijkstra(candidates, s, max)
    print(str(path).replace("[", "").replace("]", "").replace(",", ""))


def selectMinDistance(distances, visited):
    minDist = float('inf')
    bestItem = 1
    for i in range(1, len(distances)):
        if not visited[i] and distances[i] < minDist:
            minDist = distances[i]
        bestItem = i
    return bestItem


def dijkstra(g, dest, max):
    n = len(g)
    distances = [float('inf')] * n
    visited = [False] * n
    prev = [-1] * n
    prev_dis = [-1] * n
    distances[1] = 0
    visited[1] = True
    # Start visiting the graph
    for start, end, weight in g[1]:
        distances[end] = weight
        prev[end] = start
        prev_dis[end] = weight
    for i in range(1, len(g)):  # Greedy loop
        for start, end, weight in g[i]:
            if end != 1 and prev[end] == -1:
                prev[end] = start
        nextNode = selectMinDistance(distances, visited)
        visited[nextNode] = True
        for start, end, weight in g[nextNode]:
            if distances[end] > distances[start] + weight:
                prev[end] = start
                prev_dis[end] = weight
            distances[end] = min(distances[end], distances[start] + weight)
    node = dest
    path = []
    acc = 0
    # visit the nodes back and retrieve the path
    while node != 1:
        path.append(node)
        acc += prev_dis[node]
        node = prev[node]
    if acc > max:
        path.reverse()
        while acc > max:
            node = path.pop()
            acc -= prev_dis[node]
        path.reverse()
    return path


#MAIN PROGRAMME
enemies = []
n, m, c = map(int, input().strip().split())

for _ in range(m):
    enemies.append([])

for _ in range(m):
    u, v, p = map(int, input().strip().split())
    enemies[u].append([u, v, p])
    enemies[v].append([v, u, p])
for _ in range(n):
    i, t = map(str, input().strip().split())

a, b, s = map(str, input().strip().split())

dijkstra(enemies,v)

