import sys

sys.setrecursionlimit(10**5)
def dfs(pre_node, cur_node, distance):
    global total
    if node_weight[cur_node] < distance:
        return
    total+=1
    # print(cur_node, distance)
    for node,w in tree[cur_node]:
        if node == pre_node: continue
        dfs(cur_node, node, distance + w)



n = int(input())

node_weight  =[0]+ list(map(int, input().split()))

tree = [[]for i in range(n+1)]
for i in range(n-1):
    a = i+2
    b, w = map(int,input().split())
    tree[a].append([b,w])
    tree[b].append([a,w])

total = 0

dfs(-1,1,0)

res= n - total
print(res)
