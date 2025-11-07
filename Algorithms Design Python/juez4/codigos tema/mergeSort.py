from random import randint

def merge(first, second, output):
    f = s = k = 0
    while f < len(first) and s < len(second):
        if first[f] <= second[s]:
            output[k] = first[f]
            f += 1
        else:
            output[k] = second[s]
            s += 1
        k += 1

    r = f if s == len(second) else s
    reminder = first if s == len(second) else second

    for i in range(r, len(reminder)):
        output[k] = reminder[i]
        k += 1

def mergeSort(elements):
    if len(elements) == 1: #ojo que podría merecer la pena ordenar con un método iterativo
        return
    else:
        mid = len(elements) // 2
        left = elements[:mid]
        right = elements[mid:]
        mergeSort(left)
        mergeSort(right)
        merge(left, right, elements)


#MergeSort
def testMergeSort():
    print("Testing ....", end = " ")
    for _ in range(100000):
        input = []
        n = randint(1, 100)
        for j in range(n):
            input.append(randint(-50, 50))
        copy = input[:]
        mergeSort(input)
        copy.sort()
        assert copy == input
    print("Done")




testMergeSort()