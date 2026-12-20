import sys

sys.setrecursionlimit(10**5)
def dfs(cur_node):
    global cnt

    res[cur_node] = cnt
    cnt += 1
    for node in graph[cur_node]:
        if node in visit: continue
        visit[node] = True
        dfs(node)

n,m,r = map(int, input().split())

graph = [[]for _ in range(n+1)]

for _ in range(m):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

for i in graph:
    i.sort()

visit = {}
res = [0]*(n+1)
visit[r] = True
cnt = 1
dfs(r)

for i in res[1:]:
    print(i)
