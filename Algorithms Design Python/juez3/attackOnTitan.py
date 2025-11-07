def attack(graph):
    res = kruskal(graph)
    print("jalisco"+str(res))
    if res % 5 == 0:
        res = res // 5
    else:
        res = res // 5 + 1
    return res


def kruskal(g):
    candidates = sortdata(g)
    print(candidates)
    components = list(range(len(g)))
    count = len(components) - 1
    sol = 0
    i = 0
    while count > 0 and i < len(candidates):
        (weight, start, end) = candidates[i]
        if components[start] != components[end]:
            print(start,end)
            sol += weight
            count -= 1
            updateComponents(components, components[start], components[end])
        i += 1
    return sol


def updateComponents(components, new_id, old_id):
    for i in range(len(components)):
        if components[i] == old_id:
            components[i] = new_id
    print(components)



def sortdata(g):
    candidates = []
    for adjs in g:
        for (start, end, weight) in adjs:
            candidates.append((weight, start, end))
    candidates.sort()
    return candidates


n, m = map(int, input().strip().split())

graph = []

for _ in range(n):
    graph.append([])
for i in range(m):
    u, v, w = map(int, input().strip().split())
    graph[u].append([u, v, w])
    graph[v].append([v, u, w])
print(graph)

print(attack(graph))
