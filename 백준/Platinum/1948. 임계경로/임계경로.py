import sys 

sys.setrecursionlimit(10**5)

def dfs(pre_node, cur_node):
    if visit[cur_node]:return node_last_time[cur_node]
    visit[cur_node] = True
    long_v = 0
    for node, v in graph[cur_node]:
        long_v = max(long_v,dfs(cur_node, node) + v)

    node_last_time[cur_node] = long_v
    return long_v
def dfs2(pre_node, cur_node):
    global res2
    if visit[cur_node]: return
    visit[cur_node] = True
    for node,v in graph[cur_node]:
        if node_last_time[cur_node] == v + node_last_time[node]:
            res2 += 1
            dfs2(cur_node,node)


n = int(input())
graph = [[] for i in range(n+1)]

m = int(input())
for _ in range(m):
    a,b,v = map(int,input().split())
    graph[a].append([b,v])
node_last_time = [0]*(n+1)

a,b = map(int,input().split())
visit = [False]*(n+1)
res = dfs(-1, a)
visit = [False]*(n+1)
res2 = 0

dfs2(-1, a)
print(res,res2,sep="\n")