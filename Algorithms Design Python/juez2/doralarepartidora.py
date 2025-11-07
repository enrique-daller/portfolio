# Waiting time
n = input()
n = int(n)
listafinal = []
for _ in range(n):
    C, T = map(int, input().strip().split())
    listafinal.append(T)
listafinal.sort()
temp = 0
result = 0
resufinal = 0
for i in range(n):

    result += listafinal[i]
    temp = result
    resufinal += result
print(resufinal)
