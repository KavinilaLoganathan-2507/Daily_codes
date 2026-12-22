
#1D array

arr = [10, 15, 20, 25, 30, 35, 4]

even= []
odd = []

for i in range (len(arr)):
    if arr[i]% 2 == 0:
        even.append(arr[i])
    else:
        odd.append(arr[i])

print(odd)
print(even)

#2D array 

arr = [
    [10, 15, 20],
    [25, 30, 35],
    [40, 45, 50]
]

even= []
odd = []
for j in  range(len(arr)):
    for k in range(len(arr[j])):
        if arr[j][k]% 2 == 0:
            even.append(arr[j][k])
        else:
            odd.append(arr[j][k])

print(even)
print(odd)
