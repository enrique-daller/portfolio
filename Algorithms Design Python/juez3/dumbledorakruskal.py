def attack(graph):
    kruskal(graph)

    #print("Coste total:", end=" ")
    #print(res)



def kruskal(g):
    coste = [0]*(len(g))

    candidates = sortdata(g)
    print(candidates)

    components = list(range(len(g)))

    count = len(components) - 1
    sol = 0
    i = 0


    while count > 0 and i < len(candidates):

        (weight, start, end) = candidates[i]

        if components[start] != components[end]:

            sol += weight
            count -= 1


            coste[start] += weight
            coste[end] += weight
            updateComponents(components, components[start], components[end])
        i += 1
    print("Coste total:", end=" ")
    print(sol)

    for i in range(len(coste)):
        print("H",end="")
        print(i,end="")
        print(":",end=" ")
        print(coste[i])

    #return sol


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
   # print(candidates)
    return candidates


n, m = map(int, input().strip().split())

graph = []

for _ in range(n):
    graph.append([])
for i in range(m):
    h1, h2, c = map(int, input().strip().split())
    graph[h1].append([h1, h2, c])
    graph[h2].append([h1, h2, c])

#print(graph)
attack(graph)
