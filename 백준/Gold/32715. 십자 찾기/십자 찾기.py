n, m = map(int, input().split())

k = int(input())

lst = [list(map(int, input().split())) for i in range(n)]

prefix_l = [[0]*m for _ in range(n)]
prefix_r = [[0]*m for _ in range(n)]
prefix_u = [[0]*m for _ in range(n)]
prefix_d = [[0]*m for _ in range(n)]
for r in range(n):
    cnt = 0
    for c in range(m):
        if lst[r][c] == 0:
            cnt = 0
        else:
            cnt += 1
        prefix_l[r][c] = cnt
for r in range(n):
    cnt = 0
    for c in range(m-1,-1,-1):
        if lst[r][c] == 0:
            cnt = 0
        else:
            cnt += 1
        prefix_r[r][c] = cnt

for c in range(m):
    cnt = 0
    for r in range(n):
        if lst[r][c] == 0: cnt = 0
        else: cnt += 1
        prefix_u[r][c] = cnt

for c in range(m):
    cnt = 0
    for r in range(n-1,-1,-1):
        if lst[r][c] == 0: cnt = 0
        else: cnt += 1
        prefix_d[r][c] = cnt

# print(*prefix_l, sep = "\n")
# print(*prefix_r, sep = "\n")
# print(*prefix_u, sep = "\n")
# print(*prefix_d, sep = "\n")
total = 0

for r in range(n):
    for c in range(m):

        if min(prefix_l[r][c],prefix_r[r][c],prefix_d[r][c],prefix_u[r][c])-1 >= k:
            total += 1

print(total)