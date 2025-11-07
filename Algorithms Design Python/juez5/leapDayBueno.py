
filas,columnas =map(int,input().strip().split())

laberinto = []
for _ in range(filas):
    fila = list(map(int,input().strip().split()))
    laberinto.append(fila)

i = 0
for fila in laberinto:
    j = 0
    for num in fila:
        if num == 3:
            posXini = i
            posYini = j
        j+= 1
    i+=1


movimientosSencillos=[(-1,0), (1,0), (0,-1), (0,1)]
movimientosDobles = [(-2,0), (2,0), (0,-2), (0,2)]
laberinto[posXini][posYini] = 1

'''for fila in laberinto:
    print(fila)
print("")'''
def esFactible (tablero,nuevaX, nuevaY,esDoble):
    if (nuevaX < 0) or nuevaX >= filas or (nuevaY < 0) or nuevaY >= columnas:
        return False

    if (tablero[nuevaX][nuevaY]==0 or tablero[nuevaX][nuevaY] == 4):
        return True
    if tablero[nuevaX][nuevaY]==2 and not esDoble:
        return True
    else:
        return False
def BT (tablero, etapa, mov_relativos,movimientosDobles,pasos,filas,columnas,mejorRecorrido,esDoble,contDobles):
    intento=0
    while intento<=3:
        if not esDoble:
            nuevaX=etapa[0]+mov_relativos[intento][0]
            nuevaY = etapa[1] + mov_relativos[intento][1]
        else:
            nuevaX = etapa[0] + movimientosDobles[intento][0]
            nuevaY = etapa[1] + movimientosDobles[intento][1]
        if esFactible (tablero,nuevaX, nuevaY,esDoble):
            contDobles += 1
            casilla = tablero[nuevaX][nuevaY]
            tablero[nuevaX][nuevaY]=1
            pasos +=1
            if casilla == 4:
                if pasos < mejorRecorrido[0]:
                    mejorRecorrido[0] = pasos
            else:
                if contDobles % 2 == 0:
                    BT (tablero, (nuevaX, nuevaY), mov_relativos,movimientosDobles,pasos,filas,columnas,mejorRecorrido,False,contDobles)
                else:
                    BT(tablero, (nuevaX, nuevaY), mov_relativos, movimientosDobles, pasos, filas, columnas,mejorRecorrido, True, contDobles)
            tablero[nuevaX][nuevaY]=casilla
            pasos-= 1
            contDobles-=1
        intento+=1

mejorRecorrido = [filas*columnas]
BT (laberinto, (posXini,posYini), movimientosSencillos,movimientosDobles,1,filas,columnas,mejorRecorrido,False,0)
print(mejorRecorrido[0])