

n, m, d = map(int,input().split())
l = []



for i in range(n):
    temp = list(map(int,input().split()))
    temp.sort()
    for j in range(m):
        temp[j] += d*i
    l.append(temp)
f = False
for i in range(1,n):
    for j in range(m):
        if l[i-1][j] >= l[i][j]:
            f = True

if f:
    print("NO")
else:
    print("YES")

