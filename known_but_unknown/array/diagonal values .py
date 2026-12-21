
arr = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if i == j:
            print(arr[i][j])
