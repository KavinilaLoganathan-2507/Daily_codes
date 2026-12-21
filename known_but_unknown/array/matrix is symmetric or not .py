arr = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]

is_symmetric = True

for i in range(len(arr)):
  for j in range(len(arr)):
    if arr[i][j] != arr[j][i]:
      is_symmetric = False
    else:
      break
  if not is_symmetric:
    break

if is_symmetric:
  print("Symmetric Matrix")
else:
  print("Not a Symmetric Matrix")
