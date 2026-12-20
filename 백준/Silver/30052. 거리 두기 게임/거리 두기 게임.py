n, m = map(int, input().split())

d = int(input())

l = [[0]*m for i in range(n)]


for i in range(0,n):
    for j in range(0,m):
        if abs(0-i) + abs(0-j) < d:
            l[i][j] += 1
        if abs(n-1 - i) + abs(0-j) < d:
            l[i][j] += 1
        if abs(0-i) + abs(m-1-j) < d:
            l[i][j] += 1
        if abs(n-1-i) + abs(m-1-j) < d:
            l[i][j] += 1

cnt = 0
for i in range(n):
    for j in range(m):
        if l[i][j] == 4:
            cnt += 1
print(cnt)


