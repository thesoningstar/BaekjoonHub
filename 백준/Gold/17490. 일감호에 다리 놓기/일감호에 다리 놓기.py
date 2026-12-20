import sys

sys.setrecursionlimit(10**6+500)
input = sys.stdin.readline
def dfs(node):
    global min_cnt
    if visit[node]: return
    if min_cnt > bridge_cnt[node]:min_cnt = bridge_cnt[node]
    visit[node] = True
    for i in graph[node]:
        dfs(i)

n, m, k = map(int, input().split())
bridge_cnt = list(map(int, input().split()))
graph = [[] for i in range(n)]

for i in range(n):
    graph[i].append((i-1)%n)
    graph[i].append((i+1)%n)

for i in range(m):
    a, b = map(int, input().split())
    a-=1
    b-=1
    a%=n
    graph[a].remove(b)
    graph[b].remove(a)

visit = [False]*(n)

total = 0
for i in range(n):
    min_cnt = 5000000001
    dfs(i)
    if min_cnt == 5000000001:continue
    total += min_cnt


if total > k and k not in [0,1] : print("NO")
else: print("YES")