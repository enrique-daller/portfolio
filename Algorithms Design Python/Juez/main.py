N = int(input())
M = int(input())
altura_maxima = 0
altura_minima = 200
numero_si=0
numero = list(map(int, input().strip().split()))
aux1 = 0
aux2 = 0
aux3 = altura_minima
aux4 = altura_maxima

for numero in numero:
    if numero > aux4:
        altura_maxima = aux1

    if numero < aux3:
        altura_minima = aux2

    if numero >= M:
        numero_si += 1
    aux1 += 1
    aux2 += 1


print(str(altura_minima) + " " + str(altura_maxima) + " " + str(numero_si))