import sys
sys.setrecursionlimit(10**5)

def dfs(pre_node, cur_node, depth, k):
    global res

    if k == id_l[cur_node]:
        res = depth

    for node in tree[cur_node]:
        dfs(cur_node, node, depth + 1, k)

    return

n, k = map(int, input().split())
tree = [[] for i in range(n+1)]

for i in range(n-1):
    a,b = map(int,input().split())
    tree[a].append(b)

res = 0

id_l = list(map(int, input().split()))

dfs(1,0,0,k)

print(res)
