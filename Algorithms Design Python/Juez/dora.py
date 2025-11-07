empleados = list(map(int, input().strip().split()))
print(empleados)
g = []
for i in range(10):
    g.append(0)
for empleado in empleados:
    if empleado != -1:
        g[empleado] += 1
g1 = []
for i in range(10):
    if g[i] >= 3:
        g1.append(i)

print(*g1)
