
arr = [
    [1, 7, 3],
    [4, 8, 6],
    [2, 5, 9]
]

for i in range(len(arr)):
    for j in range(len(arr[i])):

        row_min = min(arr[i])
        col_max = max(arr[k][j] for k in range(len(arr)))

        if arr[i][j] == row_min and arr[i][j] == col_max:
            print("Saddle point:", arr[i][j])
