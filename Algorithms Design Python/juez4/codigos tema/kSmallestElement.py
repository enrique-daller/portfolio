from random import randint

def kSmallestElement(elements, k):
    pivot = elements[k]

    #loop all over the array and add it to low if x < pivot
    low = [x for x in elements if x < pivot]
    print(low)
    if k < len(low):
        return kSmallestElement(low, k)

    k -= len(low)
    equal = [x for x in elements if x == pivot]
    if k < len(equal):
        return pivot

    k -= len(equal)
    high = [x for x in elements if x > pivot]
    return kSmallestElement(high, k)


def median(elements):

    k = (len(elements) - 1) // 2
    return kSmallestElement(elements, k)


#kSmallestElement


def test():
    print("Testing ...")
    for _ in range(10000):
        n = randint(1,100)
        a = [randint(0,99) for i in range(n)]
        copy = a[:]
        copy.sort()
        expMedian = copy[(len(copy) - 1) // 2]
        med = median(a)
        assert med == expMedian
    print("Done.")

print(kSmallestElement([5, 2, 4, 5, 6], 0))
#test()