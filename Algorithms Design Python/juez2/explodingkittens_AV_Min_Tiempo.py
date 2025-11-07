def getBestCandidate(diccionario, candidates):
    mejorCandidato = -1
    mejorRiesgo = float('1000')
    resul = float(0)
    for i in candidates:
        resul = float(diccionario['riesgo'][i]) / float(diccionario['beneficio'][i])
        if resul < mejorRiesgo:
            mejorCandidato = i
            mejorRiesgo = resul

    return mejorCandidato


def mejorCarta(diccionario, riesgototal):
    n = len(diccionario['nombre'])

    candidates = set()
    for i in range(n):
        candidates.add(i)

    nombres = []
    riesgo = 0

    while candidates and (riesgo <= riesgototal):
        bestCandidate = getBestCandidate(diccionario, candidates)
        candidates.remove(bestCandidate)
        nombres.append(diccionario['nombre'][bestCandidate])
        riesgo = riesgo + int(diccionario['riesgo'][bestCandidate])

    print(*nombres)

    # for valor in diccionario['nombre']:
    # print(valor)
    #  print("hola")
    # set_indices.add(i)
    # se agrega 0,1,2....


if __name__ == '__main__':

    N, M = map(int, input().strip().split())
    # Basicamente me creo un diccionario con clave:valor. El valor seran arrays de nombres, etc.
    # Otra opcion es hacerlo asi:
    # diccionario = {}
    # diccionario['nombre'] = [] * N
    # diccionario['riesgo'] = [] * N
    # diccionario['beneficio'] = [] * N
    diccionario = {'nombre': [] * N, 'riesgo': [] * N, 'beneficio': [] * N}

    # se pone _ poe ser un valor absurdo, no hace falta
    # Rellenamos el diccionario con cada dato. es un diccionario de arrays..?
    for _ in range(N):
        nom, r, b = map(str, input().strip().split())
        diccionario['nombre'].append(nom)
        diccionario['riesgo'].append(r)
        diccionario['beneficio'].append(b)

    mejorCarta(diccionario, M)
