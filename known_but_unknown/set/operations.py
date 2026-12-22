

arr_1 = [10, 15, 20, 25, 30, 35, 4]
arr_2 = [10, 15, 20, 25]

res = set(arr_1) | set(arr_2)
res_2 = set(arr_1) & set(arr_2)
res_3 = set(arr_1) - set(arr_2)
res_4 = set(arr_1) ^ set(arr_2)


print(sorted(res))
print(sorted(res_2))
print(sorted(res_3))
print(sorted(res_4))


# print(sorted(list(res_4)))
