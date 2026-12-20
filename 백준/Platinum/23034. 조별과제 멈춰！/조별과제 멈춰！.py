def find(x):
    if parent[x] == x:
        return x
    parent[x] = find(parent[x])
    return parent[x]

def union(a,b):
    a = find(a)
    b = find(b)
    parent[a] = b

def dfs(start_node,p_node,cur_node,max_edge):
    min_line[start_node][cur_node] = max_edge

    # print(p_node,cur_node)
    for node in mst_gragh[cur_node]:
        if node[0] == p_node:
            continue
        dfs(start_node, cur_node, node[0], max(max_edge,node[1]))


n, m = map(int,input().split())
edge = []

parent = list(range(n+1))

for i in range(m):
    a,b,c = map(int, input().split())
    edge.append([c,a,b])

edge.sort()
edge_cnt = 0
mst_gragh = [[]for i in range(n+1)]
mst_weight = 0

for c,a,b in edge:
    if edge_cnt == n-1:
        break
    if find(a) != find(b):
        union(a,b)
        edge_cnt += 1
        mst_weight += c
        mst_gragh[a].append([b,c])
        mst_gragh[b].append([a,c])

min_line = [[0]*(n+1)for i in range(n+1)]

for i in range(1,n+1):
    dfs(i,0,i,0)

q = int(input())

for i in range(q):
    a,b = map(int,input().split())
    res = mst_weight - min_line[a][b]
    #
    print(res)