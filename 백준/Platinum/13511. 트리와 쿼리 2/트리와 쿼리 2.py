def make_sparse_table(n):
    # sparse_table.append(list(range(n+1)))
    sparse_table.append(node_p)
    for i in range(20):
        sparse_table.append([0]*(n+1))
    for i in range(1,21):
        for j in range(1,n+1):
            sparse_table[i][j] = sparse_table[i-1][sparse_table[i-1][j]]
def dfs(n,p,w,level):
    node_p[n] = p
    prefix_s[n] = w
    node_level[n] = level
    for i in graph[n]:
        if i[0] == p:
            continue
        dfs(i[0],n,w+i[1],level+1)

def sparse_query(k,b):
    for i in range(20):
        if k&1:
            b = sparse_table[i][b]
        k >>= 1
    return b

def lower_bound(a,b,low,hi):
    while hi-low > 0:
        m = (hi + low)//2
        if sparse_query(m,a) == sparse_query(m,b):
            hi = m
        else:
            low = m+1
    return hi


def find_lca(a,b):
    if node_level[a] > node_level[b]:
        a , b = b , a
    move = node_level[b]-node_level[a]
    b = sparse_query(move,b)
    if a == b:
        return a
    lca_node = sparse_query(lower_bound(a,b,1,node_level[b]),b)
    return lca_node

import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)
n = int(input())
graph = [[]for i in range(n+1)]
sparse_table = []
node_p = [0]*(n+1)
prefix_s = [0]*(n+1)
node_level = [0]*(n+1)
for i in range(n-1):
    a,b,w =  map(int,input().split())
    graph[a].append([b,w])
    graph[b].append([a,w])

dfs(1,0,0,0)

make_sparse_table(n)


q = int(input())


for i in range(q):
    query = list(map(int,input().split()))
    a,b = query[1],query[2]
    lca = find_lca(a, b)

    if query[0] == 1:
        result = prefix_s[a]+prefix_s[b] - 2*prefix_s[lca]
        print(result)
    else:
        k = query[3]-1
        if k <= node_level[a]-node_level[lca]:
            print(sparse_query(k,a))
        else:
            k -= (node_level[a]-node_level[lca])
            k = node_level[b]-node_level[lca] - k
            print(sparse_query(k,b))


