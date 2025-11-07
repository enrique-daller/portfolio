def esFactible(celda,numeroenemigos,x,y,distanciamaxima,direcciones,N,M):
    return 0 <= x < N and 0<=y<M and celda[x][y]!=-1 and celda[x][y]!=10 and distanciamaxima>0 and temporal>0


def caballeroLuna(celda,numeroenemigos,x,y,distanciamaxima,direcciones,saltos,N,M,temporal,distemp):

    if(numeroenemigos == 0):
        return "ATACA"
    contador=0

    while contador < 4:

        nuevafila= x + direcciones[contador][0]
        nuevacolumna = y + direcciones[contador][1]
        #print(f"Debug: x={nuevafila}, y={nuevacolumna}, distanciamaxima={distanciamaxima}, enemigos={temporal}")

        if esFactible(celda,temporal,nuevafila,nuevacolumna,distanciamaxima,direcciones,N,M):

            oldvalue= celda[nuevafila][nuevacolumna]

            saltos+=1
            distanciamaxima-=1


            if(celda[nuevafila][nuevacolumna]==1):
                temporal -=1
            celda[nuevafila][nuevacolumna] = 10
            #print(f"Debug: x={nuevafila}, y={nuevacolumna}, distanciamaxima={distanciamaxima}, enemigos={temporal},saltos={saltos}")

            if(temporal==0):
                if saltos <= distemp:

                    return "ATACA"
            else:
                if caballeroLuna(celda, numeroenemigos, nuevafila, nuevacolumna, distanciamaxima, direcciones, saltos,N,M,temporal,distemp)=="ATACA":
                    return "ATACA"

            celda[nuevafila][nuevacolumna]=oldvalue
            saltos-=1
            distanciamaxima+=1
            if oldvalue==1:
                temporal+=1
        contador+=1
    return "CORRE"
N,M,E = map(int,input().strip().split())

celda= []
direcciones = [(1,0),(-1,0),(0,1),(0,-1)]
saltos=0

for _ in range((N)):
    opcion=list(map(int,input().strip().split()))
    celda.append(opcion)

X,Y,D = map(int,input().strip().split())
celda[X][Y] =10
distemp=D

temporal = E

print(caballeroLuna(celda,E,X,Y,D,direcciones,saltos,N,M,temporal,distemp))