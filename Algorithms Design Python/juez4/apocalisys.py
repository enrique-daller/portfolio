def binarySearch(data1, data2):
    for target in data2:
        low, high = 0, len(data1) - 1
        found = False

        while low <= high:
            mid = (low + high) // 2

            if str(data1[mid]) == target:
                found = True
                break
            elif str(data1[mid]) < target:
                low = mid + 1
            else:
                high = mid - 1

        if found:
            anterior = data1[mid - 1] if mid > 0 else "VACIO"
            siguiente = data1[mid + 1] if mid < len(data1) - 1 else "VACIO"
            print(anterior, siguiente)
        else:
            print(target, "no se ha encontrado")

data1 = list(map(str, input().strip().split()))
m = int(input().strip())
data1.sort()

data2 = []
for _ in range(m):
    element = input().strip()
    data2.append(element)
print(data1,data2)
binarySearch(data1, data2)
