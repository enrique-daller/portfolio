def elegir_cartas(num_cartas, riesgo_maximo, cartas):
    # Ordenar las cartas por la proporción beneficio/riesgo de forma descendente
    cartas_ordenadas = sorted(cartas, key=lambda x: x[2]/x[1], reverse=True)

    cartas_elegidas = []
    riesgo_actual = 0

    # Iterar sobre las cartas ordenadas
    for carta in cartas_ordenadas:
        # Verificar si agregar la carta superaría el riesgo máximo
        if riesgo_actual + carta[1] <= riesgo_maximo:
            cartas_elegidas.append(carta[0])
            riesgo_actual += carta[1]

    return cartas_elegidas

# Entrada de ejemplo
num_cartas, riesgo_maximo = map(int, input().split())

cartas = []
for _ in range(num_cartas):
    nombre, riesgo, beneficio = input().split()
    cartas.append((nombre, int(riesgo), int(beneficio)))

# Obtener las cartas elegidas
cartas_elegidas = elegir_cartas(num_cartas, riesgo_maximo, cartas)

# Imprimir el resultado
print(" ".join(cartas_elegidas))
