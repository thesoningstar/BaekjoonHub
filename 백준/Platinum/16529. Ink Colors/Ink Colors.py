import sys

sys.setrecursionlimit(10**5)

def dfs( c_node):
    global total
    arms, legs = 0, 0

    for node in graph[c_node]:
        temp = dfs(node)
        if temp == 1:
            arms += 1
        elif temp == 2:
            legs += 1

    if c_node != 1 and ((arms>=2 and legs) or (arms + legs-1 >= 2 and legs)) :
        total+=1
        return 0
    if arms+legs > 1:
        return 2
    return 1

total = 0

n = int(input())

graph = [[]for i in range(n+1)]
lst = list(map(int, input().split()))

for i in range(n-1):
    a,b = i+2, lst[i]
    graph[b].append(a)

dfs(1)
print(total)
