# Leer entrada
N, W = map(int, input().strip().split())  # numJug, penalizacionMaxima

jugadores = []
for _ in range(N):
    nombre, puntosAportados, penalizacionAportada = map(str, input().strip().split())
    jugadores.append([nombre, int(puntosAportados), int(penalizacionAportada)])


# Función de mochila con backtracking
def mochilaBT(jugadores, penMaxima, indice, valorActual, PenalizacionActual, jugadoresElegidos):
    if indice == len(jugadores):  # Caso base: si llegamos al tamaño máximo de la mochila
        return valorActual, PenalizacionActual, jugadoresElegidos

    # Probar combinaciones sin añadir el jugador actual
    mejorValorMax, penalizacionAdjuntaAlMax, jugadoresElegidosMejor = mochilaBT(jugadores, penMaxima, indice + 1,
                                                                                valorActual, PenalizacionActual,
                                                                                jugadoresElegidos.copy())

    # Probar añadiendo el jugador actual
    if PenalizacionActual + jugadores[indice][2] <= penMaxima:
        jugadoresElegidos.append(jugadores[indice][0])
        valor, penalizacion, jugadoresElegidos = mochilaBT(jugadores, penMaxima, indice + 1,
                                                           valorActual + jugadores[indice][1],
                                                           PenalizacionActual + jugadores[indice][2], jugadoresElegidos)
        if valor > mejorValorMax:
            mejorValorMax, penalizacionAdjuntaAlMax, jugadoresElegidosMejor = valor, penalizacion, jugadoresElegidos.copy()
        jugadoresElegidos.pop()  # Deshacer la adición para explorar otras combinaciones

    return mejorValorMax, penalizacionAdjuntaAlMax, jugadoresElegidosMejor


# Ejecutar el algoritmo
mejorValorMax, penalizacionAdjuntaAlMax, jugadoresElegidos = mochilaBT(jugadores, W, 0, 0, 0, [])

# Contar las apariciones de los jugadores en todas las combinaciones
apariciones_jugadores = {}
for jugador in jugadoresElegidos:
    apariciones_jugadores[jugador] = apariciones_jugadores.get(jugador, 0) + 1

# Si hay menos de tres jugadores en las apariciones, seleccionamos los tres mejores según su ratio de puntos aportados sobre penalización aportada
while len(apariciones_jugadores) < 3:
    # Seleccionamos los jugadores con el mejor ratio
    jugadores.sort(key=lambda x: x[1] / x[2], reverse=True)
    for jugador in jugadores:
        if jugador[0] not in apariciones_jugadores:
            apariciones_jugadores[jugador[0]] = 0
            break

# Imprimir los resultados de la mochila
print(mejorValorMax, penalizacionAdjuntaAlMax)

# Imprimir los jugadores elegidos
jugadoresElegidos.sort()
print(*jugadoresElegidos)

# Ordenar los jugadores por su frecuencia
apariciones_jugadores = sorted(apariciones_jugadores.items(), key=lambda x: (-x[1], x[0]))
apariciones_jugadores.sort()
# Imprimir los tres jugadores que más aparecen
for jugador, _ in apariciones_jugadores[:3]:
    print(jugador,end=" ")
