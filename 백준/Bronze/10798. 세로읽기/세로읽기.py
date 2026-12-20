l = [[" "]*15 for i in range(5)]

for i in range(5):
    temp = input()
    for j in range(len(temp)):
        l[i][j] = temp[j]
    # print(l[i])

res = ""
for c in range(15):
    for r in range(5):
        if l[r][c] == " ":
            continue
        res += l[r][c]

print(res)