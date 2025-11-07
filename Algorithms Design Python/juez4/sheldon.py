def binarySearch(data, search, start, end, m, contador):
    if start > end:
        print("¿Donde esta Penny?")
    else:
        mid = (start + end) // 2
        if data[mid] == search and contador <= M:
            print( "Penny esta en la habitacion "+ str(mid) + ", se han requerido "+ str(contador) +" saltos")
        else:
            if search > data[mid]:

                return binarySearch(data, search, mid + 1, end, m, contador + 1)
            else:
                return binarySearch(data, search, start, mid - 1, m, contador + 1)


N, M, P = map(int, input().strip().split())
data1 = list(map(int, input().strip().split()))
contador = 1
binarySearch(data1, P, 0, N - 1, M, contador)
