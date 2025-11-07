import math

def kruskal(n, list_edges):
    # component ID where each node belongs to
    components = list(range(n))  # [0, 1, 2, 3, ..., N]
    count = n  # number of initial connected components
    mst = 0

    list_edges.sort()  # sorted by order: weight -> start -> end
    components_in_mst = []
    i = 0
    while len(list_edges) > i and count > 1:
        weight, start, end = list_edges[i]
        if components[start] != components[end]:
            count -= 1
            mst += weight
            __update_components__(components, components[start], components[end])
            components_in_mst.append(list_edges[i])
        i += 1
    print(mst)
    return mst, components_in_mst


# Complexity: O(E)
def __update_components__(components, old_id, new_id):
    for i in range(len(components)):
        if components[i] == old_id:
            components[i] = new_id


def readEdges():
    edges = []
    n, m = map(int, input().split())
    for _ in range(m):
        v, u, w = map(int, input().split())
        edges.append((w, v, u))
    return n, edges




n, g = readEdges()

mst, sol = kruskal(n, g)

gas = math.ceil(mst/5)
print(gas)