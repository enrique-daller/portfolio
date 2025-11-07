def luces(cualidad, concursantes, max_time):
    for concursante in concursantes:
        ratio = 0
        if cualidad == "kindness":
            ratio = concursante[3] / concursante[4]
        elif cualidad == "intelligence":
            ratio = concursante[2] / concursante[4]
        elif cualidad == "beauty":
            ratio = concursante[1] / concursante[4]
        concursante.append(ratio)
        concursante.append(ratio)
        print(concursante)
    concursantes.sort(key=lambda x: x[-1], reverse=True)
    print(concursantes)
    nombres = []
    beneficio = 0

    for concursante in concursantes:
        if max_time >= concursante[4]:
            max_time -= concursante[4]
            beneficio += concursante[1] if cualidad == "beauty" else concursante[2] if cualidad == "intelligence" else concursante[3]
            nombres.append(concursante[0])
            print(beneficio)
        else:
            beneficio += (max_time * concursante[1] / concursante[4]) if cualidad == "beauty" else (max_time * concursante[2] / concursante[4]) if cualidad == "intelligence" else (max_time * concursante[3] / concursante[4])
            nombres.append(concursante[0])
            break

    return (nombres, beneficio)

n = int(input().strip())
for _ in range(n):
    concursantes = []
    cualidad = input().strip()
    max_time = int(input().strip())
    T = int(input().strip())

    for _ in range(T):
        o, b, i, k, t = input().strip().split()
        concursantes.append([o, int(b), int(i), int(k), int(t)])
    print(concursantes)
    result = luces(cualidad, concursantes, max_time)
    print(" ".join(result[0]))
    print("{:.2f}".format(result[1]))
