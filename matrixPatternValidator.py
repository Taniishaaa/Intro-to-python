matrix = [
    [1, 2, 3],
    [4, 1, 2],
    [5, 4, 1]
]

rows = len(matrix)
cols = len(matrix[0])

# Toeplitz check
is_toeplitz = True
for i in range(1, rows):
    for j in range(1, cols):
        if matrix[i][j] != matrix[i-1][j-1]:
            is_toeplitz = False

# Symmetric check
is_symmetric = matrix == [list(row) for row in zip(*matrix)]

# Row with maximum sum
row_sums = [sum(row) for row in matrix]
max_row_index = row_sums.index(max(row_sums))

# Rotate 90° clockwise
rotated = list(zip(*matrix[::-1]))

print("Toeplitz:", is_toeplitz)
print("Symmetric:", is_symmetric)
print("Row with Max Sum:", max_row_index)
print("Rotated Matrix:")
for row in rotated:
    print(list(row))
