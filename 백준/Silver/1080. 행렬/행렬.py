def change(r,c):
    for i in range(r,r+3):
        for j in range(c,c+3):
            if a[i][j] == "0":
                a[i][j] = "1"
            else:
                a[i][j] = "0"

n, m = map(int, input().split())

a = [list(input()) for i in range(n)]
b = [list(input()) for i in range(n)]
cnt = 0
for i in range(n-2):
    for j in range(m-2):
        if a[i][j] != b[i][j]:
            change(i,j)
            cnt +=1
# print(a)
# print(b)
f = False
for i in range(n):
    for j in range(m):
        if a[i][j] !=  b[i][j]:
            f = True
if f:
    print(-1)
else:
    print(cnt)


