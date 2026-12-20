n, m = map(int,input().split())

l = [1]*(n*2-1)

for i in range(m):
    a,b,c = map(int,input().split())
    cnt = [0]*a + [1]*b + [2]*c
    for i in range(len(l)):
        l[-1-i] += cnt[-1-i]

res = [[0]*n for i in range(n)]
# print(l)
for i in range(1,n):
    res[0][-i] = l[-i]
for i in range(1,n):
    for j in range(1,n):
        res[j][i] = res[0][i]

for i in range(n):
    res[n-1-i][0] = l[i]

for i in res:
    print(*i)