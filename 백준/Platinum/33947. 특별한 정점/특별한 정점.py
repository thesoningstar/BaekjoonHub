import sys
sys.setrecursionlimit(10**6)

def dfs(p_node, c_node):
    global total
    cnt = 0
    for node in graph[c_node]:
        if node == p_node: continue
        cnt += dfs(c_node,node)
    if cnt > 1:
        total += cnt-1
        return 0
    elif c_node == 1 and (cnt > 0 or states[1]):
        total += 1
        return 0
    else:
        if states[c_node] or cnt == 1:
            return 1
        else:
            return 0
total = 0

n = int(input())
graph = [[]for i in range(n+1)]

for _ in range(n-1):
    a,b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
states = [0] + list(map(int,input().split()))

dfs(0,1)
if total == 0: total +=1
print(total-1)