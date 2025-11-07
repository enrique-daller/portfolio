def binary_search_closest(players, target):
    left, right = 0, len(players) - 1

    while left <= right:
        mid = (left + right) // 2
        if players[mid][0] == target:
            return players[mid]
        elif players[mid][0] < target:
            left = mid + 1
        else:
            right = mid - 1

    # Si el target es menor que todos los jugadores
    if right < 0:
        return players[left]
    # Si el target es mayor que todos los jugadores
    if left >= len(players):
        return players[right]

    # Devolver el jugador más cercano hacia arriba
    if target - players[right][0] < players[right][0] - target:
        return players[right]
    else:
        return players[left]

def eliminate_players(rejilla, instrucciones):
    eliminated_players = set()

    for instruccion in instrucciones:
        players = [(int(rejilla[i][j]), i, j) for i in range(len(rejilla)) for j in range(len(rejilla[i])) if rejilla[i][j] != 'X' and (i, j) not in eliminated_players]
        closest_player = binary_search_closest(players, instruccion)

        # Eliminar al jugador más cercano porr arriba
        eliminated_players.add((closest_player[1], closest_player[2]))
        rejilla[closest_player[1]][closest_player[2]] = 'X'


N = int(input())
rejilla = [input().split() for _ in range(N)]



instrucciones = list(map(int, input().split()))

print(rejilla)
print(instrucciones)
# Aplicar el algoritmo
eliminate_players(rejilla, instrucciones)

# Impresión de la rejilla resultante
for fila in rejilla:
    print(' '.join(map(str, fila)))
