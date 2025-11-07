def isFeasible(tablero,n,x,y):
    if x<0 or x >= n or y <0 or y >= n:
        return False
    if tablero[x][y] == 'x' or tablero[x][y] == 3:
        return False
    return True
def BT(tablero,n,mov_rel,etapa,fin,contPasos,nAnillos,intentoActual,mov):
    intento = 0
    while intento<4:
        nuevaX = etapa[0] + mov_rel[(intento + intentoActual) % 4][0]
        nuevaY = etapa[1] + mov_rel[(intento + intentoActual) % 4][1]
        factible = isFeasible(tablero,n,nuevaX,nuevaY)
        if factible:
            print(f"Debug: x={nuevaX}, y={nuevaY}, anillos={nAnillos}, tiempomin={contPasos},contador={intento}+intentoac={intentoActual}+tablero={tablero[nuevaX][nuevaY]}"+str(intentoActual))

            oldValue = tablero[nuevaX][nuevaY]
            tablero[nuevaX][nuevaY] = 'x'
            mov = mov +1
            if oldValue == 1:
                nAnillos = nAnillos - 1
            contPasos[0] = contPasos[0] + 1
            if nuevaX == fin[0] and nuevaY == fin[1] and nAnillos == 0:
                if contPasos[0]<contPasos[1]:
                    contPasos[1] = contPasos[0]
            else:
                BT(tablero,n,mov_rel,(nuevaX,nuevaY),fin,contPasos,nAnillos,(intento + intentoActual)%4,mov)

            tablero[nuevaX][nuevaY] = oldValue
            if oldValue == 1:
                nAnillos = nAnillos + 1
            contPasos[0] = contPasos[0] - 1
            mov = mov - 1
        if factible and intento == 0 and mov > 0:
            intento = 4
        else:
            intento = intento + 1


def imprimir(tablero,n):
    for i in range(n):
        for j in range(n):
            print(tablero[i][j], end=" ")
        print()

n = int(input().strip())
tablero = []
nAnillos = 0
for i in range(n):
    tablero.append([])
for i in range(n):
    fila = input().strip().split()
    for j in range(n):
        tablero[i].append(int(fila[j]))
        if int(fila[j])==1:
            nAnillos = nAnillos + 1

xCominezo,yCominezo,xFin,yFin = map(int,input().strip().split())
etapa = (xCominezo,yCominezo)
fin = (xFin,yFin)
mov_rel = [(1,0),(0,1),(-1,0),(0,-1)]
contPasos = [1,n*n]
tablero[xCominezo][yCominezo] = 'x'
inetntoActual = 0
movimientoAnterior = 0
print(tablero)
BT(tablero,n,mov_rel,etapa,fin,contPasos,nAnillos,inetntoActual,movimientoAnterior)
print(contPasos[1])