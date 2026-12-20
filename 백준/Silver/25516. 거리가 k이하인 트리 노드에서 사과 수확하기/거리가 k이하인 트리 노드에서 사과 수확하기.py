import sys 

sys.setrecursionlimit(10**5)
def dfs(pre_node, cur_node, depth):
    global total_cnt
    if depth <= k and apple_l[cur_node] == 1:
        total_cnt += 1

    for node in tree[cur_node]:
        dfs(cur_node, node, depth + 1)
    return


n, k = map(int, input().split())
tree = [[] for i in range(n)]

for i in range(n-1):
    p, c = map(int,input().split())
    tree[p].append(c)

apple_l = list(map(int,input().split()))
total_cnt = 0
dfs(-1,0,0)
print(total_cnt)
