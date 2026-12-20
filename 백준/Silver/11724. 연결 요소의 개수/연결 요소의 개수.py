n, m = map(int, input().split())
graph = [[] for i in range(n+1)]
visit = [False]*(n+1)
def dfs(cur_node):
    visit[cur_node] = True 
    for next_node in graph[cur_node]:
        if visit[next_node]:
            continue
        dfs(next_node)
    
for i in range(m):
    a,b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

cnt = 0 
for i in range(1,n+1):
    if not visit[i]:
        dfs(i)
        cnt += 1
print(cnt)