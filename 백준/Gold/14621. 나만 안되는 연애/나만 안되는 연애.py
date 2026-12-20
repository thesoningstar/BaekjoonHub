def find(x):
    if parent[x] == x:
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp

def union(a, b):
    a = find(a)
    b = find(b)

    if a == b:return

    parent[a] = b

n, m = map(int, input().split())
gender = [0] + list(input().split())
parent = list(range(n+1))
edge = []
for i in range(m):
    a,b,w = map(int, input().split())
    if gender[a] != gender[b]:
        edge.append([a,b,w])
edge.sort(key = lambda x :x[-1])
cnt = 0
weight = 0
for a,b,w in edge:
    if find(a) == find(b):
        continue
    union(a,b)
    weight += w
    cnt+= 1


if cnt == n-1:
    print(weight)
else:
    print(-1)