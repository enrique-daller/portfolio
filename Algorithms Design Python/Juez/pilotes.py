from collections import deque


def  bfsAux(node, graph, visited):
    q = deque()
    visited[node] = True
    q.append(node)

    while q:
        aux = q.popleft()
        for adj in graph[aux]:
            if not visited[adj]:
                q.append(adj)
                visited[adj] = True


def bfs(g):
    n = len(g)
    visited = [False] * n
    contador = 0

    for v in range(n):
        if not visited[v]:
            bfsAux(v, g, visited)
            contador += 1

    return contador


n, m = map(int, input().strip().split())

g = []

for _ in range(n):
    g.append([])

for _ in range(m):
    u, v = map(int, input().strip().split())
    g[u].append(v)
    g[v].append(u)
print(g)
print(bfs(g))
