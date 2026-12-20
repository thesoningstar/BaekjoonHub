def find(x):
    if x == parent[x ]:
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp

def union(x,y,value):
    x = find(x)
    y = find(y)
    if x != y :
        parent[x] = y
        return True
    else:
        return False



n, p = map(int,input().split())
parent = list(range(n))
node_value = [int(input()) for i in range(n)]


graph = [[]for i in range(n)]
edge = []

for i in range(p):
    a,b,v = map(int,input().split())
    a,b = a-1,b-1
    edge.append([node_value[a]+node_value[b] + v + v, a, b, v])


edge.sort()

ans = 0
for e in edge:
    t, a, b, v = e
    if union(a,b,v):
        graph[a].append([b,v])
        graph[b].append([a,v])
        ans += v

ans *= 2
for i in range(n):
    ans += node_value[i]*(len(graph[i]))

ans += min(node_value)

print(ans)
