import sys 

sys.setrecursionlimit(10**5)
def dp_dfs(cur_node, p_node):
    parent[cur_node] = p_node
    cnt = 1
    for node,weight in tree[cur_node]:
        if node == p_node: continue
        cnt += dp_dfs(node, cur_node)
    dp[cur_node] = cnt

    return dp[cur_node]
def total_dfs(cur_node, p_node):
    global total
    for node,weight in tree[cur_node]:
        if node == p_node: continue
        total += (dp[node])*weight
        total_dfs(node, cur_node)


def dfs(cur_node, p_node, w, n):
    if p_node != -1:
        central_tree[cur_node] = central_tree[p_node] -(dp[cur_node])*w +  (n-dp[cur_node])*w
        # print(central_tree[cur_node])
    for node,weight in tree[cur_node]:
        if node == p_node: continue
        dfs(node, cur_node, weight, n)


while True:
    n = int(input())
    if n == 0:break
    tree = [[] for i in range(n+1)]
    for i in range(n-1):
        a,b,w = map(int,input().split())
        tree[a].append([b,w])
        tree[b].append([a,w])
    dp = [0]*(n+1)
    parent = [0]*(n+1)
    total = 0
    dp_dfs(0,-1)
    total_dfs(0,-1)

    central_tree = [0]*(n)
    central_tree[0] = total
    # print(dp)
    dfs(0,-1,0,n)
    # print(central_tree)
    res = min(central_tree)

    print(res)



