from collections import defaultdict

def precedencia_tareas(n, relaciones):
    grafo = defaultdict(list)
    grados_entrada = [0] * n

    for a, b in relaciones:
        grafo[a].append(b)
        grados_entrada[b] += 1

    cola = []
    for i in range(n):
        if grados_entrada[i] == 0:
            cola.append(i)
    print(cola)

    ordenamiento = []

    while cola:
        actual = cola.pop(0)
        ordenamiento.append(actual)

        for vecino in grafo[actual]:
            grados_entrada[vecino] -= 1
            if grados_entrada[vecino] == 0:
                cola.append(vecino)

    return ordenamiento

def main():
    n, m = map(int, input().split())
    relaciones = [tuple(map(int, input().split())) for _ in range(m)]
    print(relaciones)
    ordenamiento = precedencia_tareas(n, relaciones)
    print(ordenamiento)

    for tarea in ordenamiento:
        print(tarea, end=' ')

if __name__ == "__main__":
    main()
