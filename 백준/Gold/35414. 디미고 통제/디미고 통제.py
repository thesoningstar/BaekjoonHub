import sys 

sys.setrecursionlimit(10**5)
def dfs(c_node):
    if visit[c_node]: return
    visit[c_node] = True
    for node in graph[c_node]:
        dfs(node)
    res.append(c_node)

n, m = map(int, input().split())

graph = [[]for i in range(n+1)]
res = []
for i in range(m):
    a,b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

visit = [False]*(n+1)

for node in range(1,n+1):
    if not visit[node]:
        dfs(node)
        res.pop()
print(len(res))
print(*res,sep="\n")
