import sys
sys.setrecursionlimit(10**5*3)

def dfs(node,p_node):
    parent[node] = p_node
    for i in graph[node]:
        dfs(i,node)

k = int(input())
l = list(map(int,input().split()))

ln = max(l)
graph = []
parent = [-1]*(ln+1)


for i in range(k+1):
    graph.append([])
for i in range(1,k):
    n = l[i]
    if len(graph[n]) == 0:
        graph[l[i-1]].append(n)
        parent[n] = l[i-1]
# print(graph)
# dfs(0,-1)

print(ln+1)
print(*parent)
