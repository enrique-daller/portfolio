def resolverCasos(num_casos, presupuesto_max, casos):
    casos_ordenados = sorted(range(num_casos), key=lambda i: casos[i][1] / casos[i][0], reverse=True)
    print(casos_ordenados)
    seleccionados = [0] * num_casos
    presupuesto_restante = presupuesto_max

    for i in casos_ordenados:
        costo, recuperacion = casos[i]
        proporcion = min(1, presupuesto_restante / costo)
        print(proporcion)
        seleccionados[i] = proporcion
        presupuesto_restante -= costo * proporcion
        if presupuesto_restante == 0:
            break

    return seleccionados

num_casos, presupuesto_max = map(int, input().split())
casos = [tuple(map(int, input().split())) for _ in range(num_casos)]

seleccionados = resolverCasos(num_casos, presupuesto_max, casos)
total_recuperado = round(sum(casos[i][1] * seleccionados[i] for i in range(num_casos)))

indices_seleccionados = [str(i) for i, valor in enumerate(seleccionados) if valor > 0]
print(" ".join(indices_seleccionados))
print(total_recuperado)
