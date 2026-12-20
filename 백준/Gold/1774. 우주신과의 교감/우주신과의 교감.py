def find(x):
    if x == parent[x]:
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp

def union(a,b):
    global mst_cnt
    a = find(a)
    b = find(b)

    if a == b : return

    parent[a] = b
    mst_cnt += 1

def distence(p1,p2):
    line1 = abs(p1[0] - p2[0])
    line2 = abs(p1[1] - p2[1])
    diagonal = line1**2 + line2**2
    return diagonal


n, m = map(int, input().split())
mst_cnt = 0
parent = list(range(n+1))
location = [list(map(int,input().split())) for i in range(n)]

for i in range(m):
    a, b = map(int, input().split())
    a -= 1
    b -= 1
    union(a, b)

edge = []
for i in range(n):
    for j in range(i+1, n):
        d = distence(location[i], location[j])
        edge.append([d, i, j])

edge.sort()

total_line = 0

for d, a, b in edge:
    if find(a) == find(b):
        continue
    union(a,b)
    total_line+= d**0.5



print("%.2f"%total_line)
