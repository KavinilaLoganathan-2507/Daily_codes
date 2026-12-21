
arr = [
    [16, 17, 4, 3],
    [5, 2, 1, 8],
    [10, 9, 8, 7]
]

for i in range(len(arr)):
    for j in range(len(arr[i])):
        leader = True

        for k in range(j + 1, len(arr[i])):
            if arr[i][j] < arr[i][k]:
                leader = False
                break

        if leader:
            print(arr[i][j], end=" ")

    print()
