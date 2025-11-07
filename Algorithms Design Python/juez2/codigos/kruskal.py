def sortCandidates(g):
    candidates = []
    for adjs in g:
        for (start, end, weight) in adjs:
            candidates.append((weight, start, end))
    candidates.sort()
    return candidates

def updateComponents(componets, newId, oldId):
    for i in range(1,  len(componets)):
        if componets[i] == oldId:
            componets[i] = newId

def greedyKruskal(g):
    #Definición de candidatos
    candidates = sortCandidates(g)
    #Inicializar la solución
    sol = 0
    components = list(range(len(g))) #[0,1,2, ..7]
    numComp = len(components) - 1

   #bucle voraz
    i = 0
    while numComp > 1 and i < len(candidates):
        #bestItem = getBestItem(XXXX)
        (weight, start, end) = candidates[i]
        if components[start] != components[end]:
            sol += weight
            numComp -= 1
            updateComponents(components, components[start], components[end])
        i += 1
    return sol


#KRUSKAL (Algoritmo voraz sobre grafos para encontrar árbol de rec. minimo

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

#g[1] -> [(1,3,1), (1,4,2), (1,7,6)]
#g[1][1] -> (1,4,2)
#(o,d,p) = g[1][1]
#o -> 1
#d -> 4
#p -> 2

sol = greedyKruskal(g)
print(sol)