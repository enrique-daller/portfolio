def filamediaok(x, y, intento, direcciones, salto, celda):
    if salto == 1:
        return True
    else:
        filamedia = x + 1 * direcciones[intento][0]
        columnamedia = y + 1 * direcciones[intento][1]
        # print(filamedia,columnamedia)
        # print("media"+celda[filamedia][columnamedia])
        return celda[filamedia][columnamedia] != 10


def es_valido(x, y, celda, salto):
    if salto == 2:
        return (
                0 <= x < N
                and 0 <= y < M
                and celda[x][y] != 2
                and celda[x][y] != 1
                and celda[x][y] != 10
        )
    if salto == 1:
        return (0 <= x < N
                and 0 <= y < M
                and celda[x][y] != 1
                and celda[x][y] != 10)


def backtracking(x, y, salida, celda, direcciones, longsol, salto):
    global filamedia, columnamedia, oldValue2, oldValue3

    intento = 0
    while intento < 4:

        if salto == 1:
            nuevafila = x + direcciones[intento][0]
            nuevacolumna = y + direcciones[intento][1]

        elif salto == 2:
            nuevafila = x + 2 * direcciones[intento][0]
            nuevacolumna = y + 2 * direcciones[intento][1]

        if es_valido(nuevafila, nuevacolumna, celda, salto) and filamediaok(x, y, intento, direcciones, salto, celda) :
            print(f"Debug: x={nuevafila}, y={nuevacolumna}, salto={salto}, sol={longsol}")

            oldValue = celda[nuevafila][nuevacolumna]
            if salto == 1:
                celda[nuevafila][nuevacolumna] = 10  # valor como diciendo "visitado"
            elif salto == 2:
                celda[nuevafila][nuevacolumna] = 10

                filamedia = x + 1 * direcciones[intento][0]
                columnamedia = y + 1 * direcciones[intento][1]
                 #print(filamedia,columnamedia)
                # print("media"+celda[filamedia][columnamedia])
                oldValue3 = celda[filamedia][columnamedia]
                if celda[filamedia][columnamedia]==4:
                    print(longsol[0]+1)
                celda[filamedia][columnamedia]=10

            longsol[0] += 1

            if nuevafila == salida[0] and nuevacolumna == salida[1]:

                if longsol[0] < longsol[1]:
                    longsol[1] = longsol[0]





            else:
                salto = 3 - salto
                backtracking(
                    nuevafila, nuevacolumna, salida, celda, direcciones, longsol, salto
                )

            celda[nuevafila][nuevacolumna] = oldValue
            if salto == 2:
                celda[filamedia][columnamedia] = oldValue3

            longsol[0] -= 1

        intento += 1

    return longsol[1]


N, M = map(int, input().strip().split())

celdas = []
entrada = (0, 0)
salida = (0, 0)
longsol = [1, N * M]

for i in range(N):
    celdas.append(list(map(int, input().strip().split())))
    for j in range(M):
        if celdas[i][j] == 3:
            entrada = (i, j)
        if celdas[i][j] == 4:
            salida = (i, j)

x = entrada[0]
y = entrada[1]
tiempoTotal = 0
salto = 1
direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]
celdas[x][y] = 10

resultado = backtracking(x, y, salida, celdas, direcciones, longsol, salto)
print(resultado)
