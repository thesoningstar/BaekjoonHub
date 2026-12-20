
def dfs(pre_node, cur_node, distance,depth):
    parent[cur_node] = pre_node
    node_distance[cur_node] = distance
    node_depth[cur_node] = depth
    for node, v in graph[cur_node]:
        if node == pre_node: continue
        dfs(cur_node, node, distance + v, depth+1)

def find_node(start_node, step):
    for i in range(31):
        if step & (1<<i):
            start_node = sparse_table[i][start_node]
    return start_node

n = int(input())
ant_p = [0] + [int(input()) for i in range(n)]
graph = [[] for i in range(n+1)]

for i in range(n-1):
    a,b,v = map(int, input().split())
    graph[a].append([b,v])
    graph[b].append([a,v])

parent = [0]*(n+1)
node_depth = [0]*(n+1)
node_distance = [0]*(n+1)
sparse_table = [[0]*(n+1) for i in range(31)]
dfs(0,1,0,1)

for i in range(1,n+1):
    sparse_table[0][i] = parent[i]

for i in range(1,31):
    for j in range(1,n+1):
        temp = sparse_table[i-1][j]
        sparse_table[i][j] = sparse_table[i-1][temp]

for i in range(1,n+1):
    if i==1:
        print(1)
        continue
    ans = i
    low = 0
    high = node_depth[i]-1
    while low <= high:
        mid = (low+high)//2
        end_node = find_node(i,mid)
        distance = node_distance[i] - node_distance[end_node]
        if distance <= ant_p[i]:
            ans = end_node
            low = mid + 1
        else:
            high = mid - 1
    print(ans)

