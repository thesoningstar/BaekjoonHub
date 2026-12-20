import sys
sys.setrecursionlimit(10**6)
def dfs(p_node, c_node):
    global total
    h = [0, 0]
    for node in graph[c_node]:
        if node == p_node : continue
        t = dfs(c_node, node)
        h.append(t)
    h.sort()
    big1 = h[-1]
    big2 = h[-2]
    if big1 + big2 >= k:
        total += 1
        return 0
    return big1+1


n, k = map(int,input().split())

graph = [[]for i in range(n+1)]

for _ in range(n-1):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)
total = 0
dfs(0,1)

print(total)
