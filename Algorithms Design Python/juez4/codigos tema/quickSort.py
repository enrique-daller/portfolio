from random import randint

def partition(v, left, right):
    pivot = v[left]
    i = left + 1
    while i < right and v[i] <= pivot:
        i  += 1

    j = right
    while j > left and v[j] > pivot:
        j -= 1

    while i < j:
        v[i], v[j] = v[j], v[i]
        i += 1
        while v[i] <= pivot:
            i += 1

        j -= 1
        while v[j] > pivot:
               j -= 1
    v[left], v[j] = v[j], v[left]
    return j


def qs_rec(arr, i, j):
    if i > j:
        return arr
    else:
        idx = partition(arr, i, j)
        qs_rec(arr,i, idx - 1)
        qs_rec(arr, idx +1, j)

def quickSort(elements):
    qs_rec(elements, 0, len(elements) - 1)


#quickSort

def testQuickSort():
    print("Testing ....", end = " ")
    for _ in range(100000):
        input = []
        n = randint(1, 100)
        for j in range(n):
            input.append(randint(-50, 50))
        copy = input[:]
        quickSort(input)
        copy.sort()
        assert copy == input
    print("Done")


testQuickSort()