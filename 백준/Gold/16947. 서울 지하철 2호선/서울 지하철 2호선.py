
import sys

sys.setrecursionlimit(10**5)
def dfs(p_node, cur_node):

    cycle_l.append(cur_node)

    if visit[cur_node]:
        cycle_l.reverse()

        for i in cycle_l:
            if cycle_check[i]:
                break
            cycle_check[i] = True
        return
    visit[cur_node] = True
    for node in graph[cur_node]:
        if p_node == node:
            continue

        dfs(cur_node, node)
    cycle_l.pop()

def dfs_distanse(p_node, cur_node, cnt):
    ans = 0
    if cycle_check[cur_node]:
        return cnt
    for node in graph[cur_node]:
        if node == p_node:
            continue
        ans = max(dfs_distanse(cur_node, node, cnt+1),ans)
    return ans

n = int(input())
cycle_check = [False]*(n+1)
graph = [[] for i in range(n+1)]
visit = [False]*(n+1)
cycle_l = []
for i in range(n):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

dfs(0,1)

to_cycle_distances = [0]*(n+1)

# print(cycle_check)
for node in range(1, n+1):
    d = dfs_distanse(0,node,0)
    to_cycle_distances[node] = d

print(*to_cycle_distances[1:])