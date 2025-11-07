
def rec_bs(v, number, low, high):
    if low > high: #caso base
        return -1 #LUEGO LO VOY A CAMBIAR
    mid = (low + high) // 2
    if v[mid] == number:
        return mid
    elif number < v[mid]:
        return rec_bs(v, number, low, mid - 1)
    else:
        return rec_bs(v, number, mid + 1, high)



def recBinarySearch(v, number):
    return rec_bs(v, number, 0, len(v) - 1)


#BinSearch

v = [1, 3, 3, 5, 6, 7, 9]

number = 4

index = recBinarySearch(v, number)