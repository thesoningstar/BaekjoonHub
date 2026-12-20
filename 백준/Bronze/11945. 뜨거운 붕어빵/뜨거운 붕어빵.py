n, m = map(int, input().split())


lst = []

for i in range(n):
    temp = list(input())
    lst.append(temp)

for i in range(n):
    lst[i] = lst[i][::-1]

for i in range(n):
    for j in range(m):
        print(lst[i][j], end="")
    print()