def construir_arbol_genealogico(n, relaciones):
    arbol = {}
    for _ in range(n):
        entrada = list(map(int, input().split()))
        padre, *hijos = entrada
        arbol[padre] = hijos
       # print(arbol)
    return arbol

def buscar_nivel(arbol, consulta):
    nivel = 0
    visitados = set()

    while consulta:
        proximos_nodos = set()
        for nodo in consulta:
            if nodo in visitados:
                continue
            visitados.add(nodo)
            # Buscar el padre y sumarle 1 porque es el hijo
            padre = next((key for key, value in arbol.items() if nodo in value), None)
            if padre is not None:
                proximos_nodos.add(padre)

        if proximos_nodos:
            nivel += 1
            consulta = proximos_nodos
        else:
            break

    return nivel+1 if nivel > 0 else 1



num_miembros = int(input())
arbol_genealogico = construir_arbol_genealogico(num_miembros, range(num_miembros))

num_consultas = int(input())
consultas = [int(input()) for _ in range(num_consultas)]

# Salida
for consulta in consultas:
    nivel = buscar_nivel(arbol_genealogico, [consulta])
    print(nivel)
