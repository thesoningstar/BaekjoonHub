l = []

n,m = map(int,input().split())

for i in range(m):
    idx = i + 1
    h1,h2 = map(int,input().split())
    l.append([h1,idx])
    l.append([h2,idx])

l.sort()

result = l[n % (m*2) - 1][1]
print(result)