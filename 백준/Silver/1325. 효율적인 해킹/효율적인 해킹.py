import sys
input = sys.stdin.readline

def dfs(node):
    stack = [node]
    visit[node] = True
    cnt = 0
    while stack:
        cur = stack.pop()
        cnt+=1
        for i in graph[cur]:
            if visit[i]:continue
            stack.append(i)
            visit[i] = True

    return cnt

n, m = map(int,input().split())


graph = [[]for i in range(n+1)]

for _ in range(m):
    a, b = map(int,input().split())
    graph[b].append(a)
ans = []

for i in range(1,n+1):
    visit = [False]*(n+1)
    ans.append(dfs(i))

big = max(ans)
# print(ans)
for i in range(n):
    if big == ans[i]:
        print(i+1,end = " ")