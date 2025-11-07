

def esPosibleMoverse(newfila, newcolumna, celda, N):
    return 0 <= newfila < N and 0 <= newcolumna < N and (celda[newfila][newcolumna] in {2, 1, 0})


def backtracking(celda, x, y, salidax, saliday, anillos, direcciones, tiempoMinimo, N, contador,aux):
    contador = 0
    contadorauxiliar = 0

    if celda[x][y] == 1:
        anillos -= 1
    while contador < 4:
        if(esPosibleMoverse(x+direcciones[aux][0],y+direcciones[aux][1],celda,N)):
            newfila = x + direcciones[aux][0]
            newcolumna = y + direcciones[aux][1]
        else:
            newfila=x+direcciones[contador][0]
            newcolumna=y + direcciones[contador][1]
            aux=contador

        if esPosibleMoverse(newfila, newcolumna, celda, N):

            print(
                f"Debug: x={newfila}, y={newcolumna}, anillos={anillos}, tiempomin={tiempoMinimo},contador={contador}+celda={celda[x][y]}")

            oldvalue = celda[newfila][newcolumna]
            if celda[newfila][newcolumna] == 1:
                anillos -= 1
            celda[newfila][newcolumna] = -1  # visitado
            tiempoMinimo[0] += 1
            if newfila == salidax and newcolumna == saliday and anillos == 0:
                if tiempoMinimo[0] < tiempoMinimo[1]:
                    tiempoMinimo[1] = tiempoMinimo[0]
            else:
                backtracking(celda, newfila, newcolumna, salidax, saliday, anillos, direcciones, tiempoMinimo, N,
                             contador,aux)

            celda[newfila][newcolumna] = oldvalue
            tiempoMinimo[0] -= 1
            if oldvalue == 1:
                anillos += 1
        contador += 1

    return tiempoMinimo[1]


N = int(input())

celda = []
anillos = 0
direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

for _ in range(N):
    valor_celda = list(map(int, input().strip().split()))
    celda.append(valor_celda)
for i in range(N):
    for j in range(N):
        if celda[i][j] == 1:
            anillos += 1

E1, E2, S1, S2 = map(int, input().strip().split())
celda[E1][E2] = -1
tiempoMinimo = [1, N * N]
contador = 0

backtracking(celda, E1, E2, S1, S2, anillos, direcciones, tiempoMinimo, N, contador,0)
print(tiempoMinimo[1])