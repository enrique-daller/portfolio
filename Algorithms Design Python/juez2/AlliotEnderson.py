def explosion(matriz, f, c, u, v):
    movimientos = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for movimiento in movimientos:
        movX, movY = movimiento
        if 0 <= (f + movX) <= u - 1:
            if 0 <= (c + movY) <= v - 1:
                matriz[f + movX][c + movY] = 'X'


def atacar(matriz_lineal, ataque, start, end, u, v, matriz):
    mid = (start + end) // 2
    if matriz_lineal[mid] == ataque:
        f = mid // v
        c = mid % v
        if matriz[f][c] != 'X':
            matriz[f][c] = 'X'
            explosion(matriz, f, c, u, v)
        else:
            while matriz[f][c] == 'X':
                if c > 0:
                    c -= 1
                elif f > 0:
                    f -= 1
                    c = v - 1
                else:
                    break
            if matriz[f][c] != 'X':
                matriz[f][c] = 'X'
                explosion(matriz, f, c, u, v)
    elif matriz_lineal[mid] < ataque:
        atacar(matriz_lineal, ataque, mid + 1, end, u, v, matriz)
    else:
        atacar(matriz_lineal, ataque, start, mid - 1, u, v, matriz)


u, v = map(int, input().strip().split())
matriz = []
matriz_lineal = []
for _ in range(u):
    fila = list(map(int, input().strip().split()))
    matriz.append(fila)
    for elemento in fila:
        matriz_lineal.append(elemento)

end = len(matriz_lineal) - 1
listaAtaques = list(map(int, input().strip().split()))
for ataque in listaAtaques:
    atacar(matriz_lineal, ataque, 0, end, u, v, matriz)

for row in matriz:
    print(*row)
