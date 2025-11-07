import copy
from math import inf


def inicializarLaberinto():
    F = 10
    C = 10
    fila = [0] * C
    laberinto = []
    for i in range(F):
        laberinto.append(fila[:])

    #paredes =[[0,2], [0,7], [1,0] ...]
    paredes = [[0, 2], [0, 7], [1, 0], [1, 2], [1, 5], [1, 6], [1, 8],[2,6],[2,8],[3,1],[3,4],[3,5],[3,6],[4,2],[4,3],[4,7],[5,5],[5,7],[6,0],[6,3],[6,4],[6,7],[6,9],[7,1],[7,2],[7,8],[7,9],[8,2],[8,4],[8,5]]

    for i in range(len(paredes)):
        x = paredes[i][0]
        y = paredes[i][1]
        laberinto[x][y] = inf
    return laberinto

def inicializarMejorSol(lab):
    mejorSol = copy.deepcopy(lab)
    mejorSol[-1][-1] = inf
    #mejorSol[len(lab)-1][len(lab)-1] = inf

    return mejorSol

def esSolucion(sol, f, c):
    return f == len(sol) -1 and c == len(sol) - 1

def esMejor(sol1, sol2):
    return sol1[len(sol1) - 1][len(sol1) -1] < sol2[len(sol2) - 1][len(sol2) -1]

def esFactible(sol, f, c):
    if f >= 0 and f < len(sol) and c >= 0 and c < len(sol[0]):
        return sol[f][c] == 0
    return False


def salirDelLaberinto(sol, mejorSol, f, c, k):
    if esSolucion(sol, f, c):
        if esMejor(sol, mejorSol):
            mejorSol = copy.deepcopy(sol)
    else:
        desp = [[1,0], [0,1], [-1,0], [0,-1]]
        for i in range(len(desp)):
            if esFactible(sol, f + desp[i][0], c + desp[i][1]):
                sol[f + desp[i][0]][c + desp[i][1]] = k
                mejorSol = salirDelLaberinto(sol, mejorSol, f + desp[i][0], c + desp[i][1], k + 1)
                sol[f + desp[i][0]][c + desp[i][1]] = 0
    return mejorSol

def imprimir(laberinto):
    for f in range(len(laberinto)):
        for c in range(len(laberinto[0])):
            if laberinto[f][c] == inf:
                print('*', end='\t')
            else:
                if laberinto[f][c] == 0:
                    print(' ', end='\t')
                else:
                    print(laberinto[f][c], end='\t')
        print()
    print()



#Laberinto
sol = inicializarLaberinto()

mejorSol = inicializarMejorSol(sol)
f = 0
c = 0
k = 1
sol[f][c] = k
mejorSol = salirDelLaberinto(sol, mejorSol, f, c, k + 1)
imprimir(mejorSol)



