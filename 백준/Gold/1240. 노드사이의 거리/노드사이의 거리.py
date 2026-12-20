def dfs(pre_node,cur_node, k, total):

    if cur_node == k:
        print(total)

    for node, w in tree[cur_node]:
        if node == pre_node: continue

        dfs(cur_node, node, k, total+w)

n, m = map(int, input().split())

tree = [[]for i in range(n+1)]
for i in range(n-1):
    a, b, w = map(int, input().split())

    tree[a].append([b, w])
    tree[b].append([a, w])

for i in range(m):
    a,b = map(int, input().split())

    dfs(-1,a,b,0)