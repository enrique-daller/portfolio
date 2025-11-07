N, M = map(int, input().strip().split())

bancos = []
plain = []
for _ in range(N):
    fila = list(map(int, input().strip().split()))
    bancos.append(fila)
    for i in fila:
        plain.append(i)

objetivos = list(map(int, input().strip().split()))
exploded_positions = set()

def explotaObjetivo(bancos, fila, columna, n, m):
    if (fila, columna) in exploded_positions:
        return
    exploded_positions.add((fila, columna))
    bancos[fila][columna] = 'X'
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for df, dc in directions:
        nf, nc = fila + df, columna + dc
        if 0 <= nf < n and 0 <= nc < m and (nf, nc) not in exploded_positions:
            exploded_positions.add((nf, nc))
            bancos[nf][nc] = 'X'

def atacaMenor(bancos, N, M, objetivo):
    for i in range(N):
        for j in range(M):
            if bancos[i][j] != 'X' and bancos[i][j] < objetivo:
                explotaObjetivo(bancos, i, j, N, M)

def explotar(bancos, plain, N, M, low, high, objetivo):
    encontrado = False
    while low <= high and not encontrado:
        mid = (low + high) // 2
        value_at_mid = plain[mid]
        if value_at_mid == objetivo:
            fila = mid // M
            columna = mid % M
            if bancos[fila][columna] != 'X':
                encontrado = True
                explotaObjetivo(bancos, fila, columna, N, M)
            else:
                atacaMenor(bancos, N, M, objetivo)
                encontrado = True
        else:
            if objetivo < value_at_mid:
                high = mid - 1
            else:
                low = mid + 1
    if not encontrado:
        atacaMenor(bancos, N, M, objetivo)

for objetivo in objetivos:
    explotar(bancos, plain, N, M, 0, len(plain) - 1, objetivo)

for fila in bancos:
    print(*fila)
