# Main prog:
n = int(input())
g1 = list(map(int, input().strip().split()))
m = int(input())
g2 = list(map(int, input().strip().split()))
p = int(input())
for _ in range(p):
    p1, p2 = map(int, input().strip().split())
    if p1 in g1 and p2 in g2:
         a = g1.index(p1)
         b = g2.index(p2)
         print(a, end=" ")
         print(b)

    else:
        print("SIN DESTINO")
