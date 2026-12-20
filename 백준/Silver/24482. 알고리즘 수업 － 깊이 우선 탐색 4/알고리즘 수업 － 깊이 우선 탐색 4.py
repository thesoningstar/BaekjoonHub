import sys
sys.setrecursionlimit(10**5*2)
def dfs(cur_node, depth):
    visit[cur_node] = depth
    for nxt_node in graph[cur_node]:
        if visit[nxt_node] != -1:
            continue
        dfs(nxt_node, depth + 1)

n,m,r = map(int, input().split())

graph = [[]for i in range(n+1)]
visit = [-1]*(n+1)

for _ in range(m):
    a,b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for i in range(1,n+1):
    graph[i].sort(reverse= True)

dfs(r, 0)

for i in visit[1:]:
    print(i)