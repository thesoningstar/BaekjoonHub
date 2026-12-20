import sys
 
 
def dfs(now, max_weight, total):
    if now == end-1:
        print(total - max_weight)
        exit(0)
    for next, d in dist[now]:
        if not visited[next]:
            visited[next] = 1
            dfs(next, max(max_weight, d), total+d)
 
 
def dfs_stack():
    stack = [[start-1, 0, 0]]
    while stack:
        now, max_weight, total = stack.pop()
        if now == end - 1:
            print(total - max_weight)
            break
        for next, d in dist[now]:
            if not visited[next]:
                visited[next] = 1
                stack.append([next, max(max_weight, d), total+d])
 
sys.setrecursionlimit(10**5)
 
input = sys.stdin.readline
N, start, end = map(int, input().split())
dist = [[] for _ in range(N)]
visited = [0] * N
 
for _ in range(N-1):
    i, j, d = map(int, input().split())  # 왼쪽방, 오른쪽방, 거리
    dist[i-1].append([j-1, d])  # dist[왼쪽점] = [오른쪽점, 거리]
    dist[j-1].append([i-1, d])  
    # dist[왼쪽점][오른쪽점] = 거리 <- 거리를 dist[N][N]으로 만들면 
    # dfs에서 다음 점을 선택할 때 for문이 무조건 N번 돌아야해서 시간초과
    # dist[왼쪽점][오른쪽점] = 0 인 곳은 빼고 탐색할 수 있도록 해야 한다.
 
visited[start-1] = 1
dfs(start-1, 0, 0)
#dfs_stack()