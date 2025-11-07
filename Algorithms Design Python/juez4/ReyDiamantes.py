

size = int(input().strip())

matrix = []
flat_list = []

for _ in range(size):
    row = list(map(int, input().strip().split()))
    matrix.append(row)
    flat_list += row
print(flat_list)
last_index = len(flat_list) - 1
print(flat_list)
targets = list(map(int, input().strip().split()))

for target in targets:
    position = search(flat_list, target, 0, last_index)
    row_index = position // size
    col_index = position % size

    while row_index < size and matrix[row_index][col_index] == "X":
        while col_index < size and matrix[row_index][col_index] == "X":
            col_index += 1
        if col_index == size:
            row_index += 1
            col_index = 0

    if row_index < size and col_index < size:
        matrix[row_index][col_index] = "X"

for row in matrix:
    print(*row)
