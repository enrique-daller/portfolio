NumJug, MaxPenalizacion = map(int, input().strip().split())
jugadores = []

for _ in range(NumJug):
    nombre, puntos, penalizacion = map(str, input().strip().split())
    jugadores.append([nombre, int(puntos), int(penalizacion)])







def elegirCombinacionConMayorPunt(combinacionesValidas):
    puntosTotales = 0
    array = []
    puntos = []
    penalizacion=[]
    puntosMax = 0
    mejor = 0
    for combinacion in combinacionesValidas:
        puntosTotales = 0
        penTota=0

        for nombre, puntuacion, pen in combinacion:
            puntosTotales += puntuacion
            penTota+=pen
        penalizacion.append(penTota)
        puntos.append(puntosTotales)
    #print(puntos)
    #print(penalizacion)
    for i in range(len(puntos)):

        if puntos[i] > puntosMax:
            puntosMax = puntos[i]
            mejor = i

    return mejor,puntos,penalizacion


def generarCombinaciones(jugadores, penMax):
    combinaciones = []
    combinacionesValidas = []


    cont = 0
    for i in range(len(jugadores)):
        combinaciones.append([])



    for i in range(len(jugadores)):
        for j in range(len(jugadores)):
            if jugadores[i][0] != jugadores[j][0]:
                combinaciones[cont].append(jugadores[j])
        cont += 1

    for combinacion in combinaciones:
        penalizacionAsumida = 0


        for nombre, beneficio, pen in combinacion:
            penalizacionAsumida += pen



        if penalizacionAsumida <= MaxPenalizacion:
            combinacionesValidas.append(combinacion)





    mejor,puntostodo,pentodo = elegirCombinacionConMayorPunt(combinacionesValidas)
    if mejor==0:
        benefMejor=0
        temporalMejor=-1
        penmaxima=penMax
        #print(jugadores)
        for i in range(len(jugadores)):
                #print(jugadores[2][2])


                if jugadores[i][1]>benefMejor and jugadores[i][2]<=penmaxima:
                    benefMejor=jugadores[i][1]
                    mejor=i
    nombres=[]
    if len(combinacionesValidas)>0:
        for i in combinacionesValidas[mejor]:
            nombres.append(i[0])
        nombres = sorted(nombres)
    else:nombres=jugadores[mejor][0]
    print(puntostodo[mejor],pentodo[mejor])

    print(*nombres)
    diccNombres={}
    for com in combinacionesValidas:
        for nombre,punt,pen in com:
            if nombre in diccNombres:
                diccNombres[nombre]+=1
            else:
                diccNombres[nombre]=1
    diccNombres=(sorted(diccNombres.items(),key=lambda x:(-x[1],x[0]),))
    #diccNombres.sort(key=lambda x:(x[1],x[0]),reverse=True)
    #print(diccNombres)


    nombress=[]
    for i in range(0,3):
        nombress.append(diccNombres[i][0])
    print(*sorted(nombress))






    # print(combinacionesValidas)


generarCombinaciones(jugadores, MaxPenalizacion)
