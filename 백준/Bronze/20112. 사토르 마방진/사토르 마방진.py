n = int(input())

lst = [list(input()) for i in range(n)]

str_a = ""
str_b = ""

for r in range(n):
    for c in range(n):
        str_a += lst[r][c]
        str_b += lst[c][r]

if str_a == str_b:
    print("YES")
else:
    print("NO")