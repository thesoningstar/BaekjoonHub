import sys 
sys.setrecursionlimit(10**5*5)
def dfs(pre_node, cur_node, depth):
    if cur_node != 1 and len(tree[cur_node])==1:
        return depth
    total = 0
    for node in tree[cur_node]:
        if node == pre_node: continue
        total += dfs(cur_node, node, depth+1)
    return total

n = int(input())

tree = [[] for i in range(n+1)]
for i in range(n-1):
    a,b = map(int,input().split())
    tree[a].append(b)
    tree[b].append(a)

total = dfs(-1,1,0)

if total % 2 == 1:
    print("Yes")
else:
    print("No")
