import sys
sys.setrecursionlimit(10**5)

def dfs(cur_node):
    global visit_cnt
    visit[cur_node] = visit_cnt
    visit_cnt += 1

    for nxt_node in graph[cur_node]:
        if visit[nxt_node] == 0:
            dfs(nxt_node)

n, m, start_node = map(int, input().split())
graph = []
for i in range(n+1):
    graph.append([])

for _ in range(m):
    a,b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for node in range(1,n+1):
    graph[node].sort(reverse = True)

visit = [0]*(n+1)
visit_cnt = 1

dfs(start_node)

for i in visit[1:]:
    print(i)
