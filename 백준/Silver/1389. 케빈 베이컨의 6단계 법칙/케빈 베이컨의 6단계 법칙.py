from collections import deque
def bfs(start):
    total = 0
    que = deque()
    que.append([start,0])
    visit[start] = True
    while que:
        temp, cnt = que.popleft()
        total += cnt
        for node in graph[temp]:
            if visit[node]: continue
            que.append([node, cnt+1])
            visit[node] = True
    return total


n, m = map(int,input().split())

graph = [[]for i in range(n+1)]
visit = [False]*(n+1)
for i in range(m):
    a, b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

kevin_bacon_cnt = [0]*(n+1)

for i in range(1,n+1):
    visit = [False]*(n+1)
    kevin_bacon_cnt[i] = bfs(i)

# print(kevin_bacon_cnt)
result = kevin_bacon_cnt.index(min(kevin_bacon_cnt[1:]))

print(result)