def dfs(cur_node, cnt):
    global k, res
    if cur_node == k:
        res = cnt
        return

    for node in graph[cur_node]:
        if visit[node]:
            continue
        visit[node] = True
        dfs(node, cnt + 1)

    return

n, k = map(int, input().split())

graph = [[] for i in range(n)]

for i in range(n):
    b = int(input())
    graph[i].append(b)

res = -1
visit = [False]*n

dfs(0,0)


print(res)