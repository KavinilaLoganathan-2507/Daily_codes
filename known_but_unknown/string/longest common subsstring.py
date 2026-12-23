s1 = "abcde"
s2 = "abfce"

longest = ""

for i in range(len(s1)):
    for j in range(i + 1, len(s1) + 1):

        sub = s1[i:j]

        if sub in s2:
            if len(sub) > len(longest):
                longest = sub

print(longest)
