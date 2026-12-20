n,m = map(int,input().split())

lst = [list(input()) for i in range(n)]


drc = [(1,0),(-1,0),(0,1),(0,-1)]


for i in range(n):
    for j in range(m):
        for dr,dc in drc:
            t_r = i + dr
            t_c = j + dc
            if t_r < 0 or t_c<0 or t_r > n-1 or t_c > m-1:
                continue
            if lst[t_r][t_c] == "B" : lst[t_r][t_c] = "W"
            else: lst[t_r][t_c] = "B"

res = [[2]*m for _ in range(n)]

for i in range(n):
    for j in range(m):
        if lst[i][j] == "B":
            res[i][j] = 3

print(1)
for row in res:
    print(*row,sep="")
