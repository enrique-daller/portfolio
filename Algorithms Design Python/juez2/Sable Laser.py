import math

n = int(input())

companeros = []

for _ in range(n):
    id, conocimiento, distancia = map(int, input().strip().split())
    companeros.append([id, conocimiento, distancia])

fuerzaTotal = int(input())



def seleccionarmejor(candidates, companeros):
    mejor = -1
    mejorRatio = -1

    for i in candidates:
        ratio = float(companeros[i][1]) / float(companeros[i][2])
        if ratio > mejorRatio:
            mejorRatio = ratio
            mejor = i

    return mejor


def isFeasible(mejor, fuerzaRestante, companeros):
    return fuerzaRestante - companeros[mejor][2] > 0


def solucionar(companeros, fuerzaTotal):
    candidates = set()
    for i in range(len(companeros)):
        candidates.add(i)

    esSol = False
    fuerzaRestante = fuerzaTotal
    sol = []
    conocimientoAdquirido = 0

    while not esSol and candidates:
        mejor = seleccionarmejor(candidates, companeros)
        candidates.remove(mejor)

        if isFeasible(mejor, fuerzaRestante, companeros):
            fuerzaRestante -= companeros[mejor][2]
            conocimientoAdquirido += companeros[mejor][1]
            sol.append(mejor)
        else:
            esSol = True
            conocimientoAdquirido += (fuerzaRestante * companeros[mejor][1]) / companeros[mejor][2]

    print(str(math.ceil(conocimientoAdquirido)) + " " + str(fuerzaTotal-fuerzaRestante))
    cont = 0
    for _ in range(0,3):

        print(sol[cont])
        cont+=1


solucionar(companeros, fuerzaTotal)
