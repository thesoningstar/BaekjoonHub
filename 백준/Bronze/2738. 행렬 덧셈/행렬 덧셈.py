n, m = map(int, input().split())

a_lst = [list(map(int,input().split())) for i in range(n)]
b_lst = [list(map(int,input().split())) for i in range(n)]
res = [[0]*m for i in range(n)]


for i in range(n):
    for j in range(m):
        res[i][j] = a_lst[i][j] + b_lst[i][j]

for row in res:
    print(*row)