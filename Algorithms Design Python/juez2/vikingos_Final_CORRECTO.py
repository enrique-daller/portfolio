import math

N,T=map(int,input().strip().split())

pelis=[]
for i in range(N):
    C,S,L=map(str,input().strip().split()) #nombre,puntuacion,duracion
    pelis.append([C,int(S),int(L),i])


def damepelis(pelis, numeroPelis, tiempoMax):
    tiempoRestante=tiempoMax
    puntos=0
    pelisElegidas=[]
    pelis.sort(key=lambda x:x[1]/x[2],reverse=True)
    #print(pelis)

    for i in range(numeroPelis):
        if tiempoRestante -pelis[i][2]>0:
            pelisElegidas.append([pelis[i][0],pelis[i][3]])
            tiempoRestante-=pelis[i][2]
            puntos+=pelis[i][1]
        else:
            pelisElegidas.append([pelis[i][0],pelis[i][3]])
            puntos+=(tiempoRestante*pelis[i][1]) /pelis[i][2]
            break
    pelisElegidas.sort(key=lambda x:x[-1])
    for peli in pelisElegidas:
        print(peli[0])
    print(math.floor(puntos))


damepelis(pelis,N,T)