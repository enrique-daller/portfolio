N=int(input().strip())


def encuentraParejas(C, M, parejas):
    beneficio=0
    parejasElegidas=[]
    tiempoRestante=M
    if C=='kindness': parejas.sort(key=lambda x:x[3]/x[4],reverse=True)
    if C=='beauty': parejas.sort(key=lambda x:x[1]/x[4],reverse=True)
    if C=='intelligence': parejas.sort(key=lambda x:x[2]/x[4],reverse=True)

    for cont in range(len(parejas)):
        if tiempoRestante-parejas[cont][4] >0:
            tiempoRestante-=parejas[cont][4]
            parejasElegidas.append(parejas[cont][0])
            if C == 'kindness': beneficio+=parejas[cont][3]
            if C == 'beauty': beneficio+=parejas[cont][1]
            if C == 'intelligence': beneficio+=parejas[cont][2]

        else:
            parejasElegidas.append(parejas[cont][0])
            if C == 'kindness': beneficio+=(tiempoRestante*parejas[cont][3]) /parejas[cont][4]
            if C == 'beauty': beneficio+=(tiempoRestante*parejas[cont][1]) /parejas[cont][4]
            if C == 'intelligence': beneficio+=(tiempoRestante*parejas[cont][2]) /parejas[cont][4]

            break

    print(*parejasElegidas)
    print("{:.2f}".format(beneficio))
for _ in range(N):
    concursantes = []
    parejas = []
    C=str(input().strip())
    M=int(input().strip())
    T=int(input().strip())

    for _ in range(T):

        o,b,i,k,t=map(str,input().strip().split())
        parejas.append([o,int(b),int(i),int(k),int(t)])

    encuentraParejas(C,M,parejas)