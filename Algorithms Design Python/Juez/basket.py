n = int(input())
g = []
min = int(input())

numeros = list(map(int, input().strip().split()))
min1 = 5000
aux1 = 0
aux2 = 0
max1 = -1
list1 = []
for i in range(n):
    if numeros[i] < min1:
        min1 = numeros[i]
        aux1 = i

    if numeros[i] > max1:
        max1 = numeros[i]
        aux2 = i
    if numeros[i] >= min:
        list1.append(i)

print(aux1, aux2, len(list1))
