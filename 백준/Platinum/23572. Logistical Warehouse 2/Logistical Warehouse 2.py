import sys
sys.setrecursionlimit(10**6)

def root_check(p_node, c_node, dis):
    res = 1
    if dis > k:
        return 1
    elif states[c_node]:
        return 0
    for node in graph[c_node]:
        if node == p_node: continue
        res = min(res, root_check(c_node, node, dis+1))
    return res


def dfs(p_node, c_node):
    global total
    big = -10**7
    small = 10**7
    for node in graph[c_node]:
        if node == p_node : continue
        t = dfs(c_node, node)
        if t > 0: big = max(big, t)
        else: small = min(small, t)
    # print(c_node,big,small)
    if big == k:
        states[c_node] = True
        # print(c_node)
        total += 1
        return -k
    elif big != -10**7 and small != 10**7 and big + small+1 <= 0:
        return small + 1
    elif big == -10**7 and small != 10**7:
        return small + 1
    elif c_node == 1 and big != -10**7:
        states[c_node] = True
        total += 1
        return 0
    else:
        return max(big+1, 1)


n, k = map(int,input().split())

graph = [[]for i in range(n+1)]
states = [False] * (n+1)
for _ in range(n-1):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)
total = 0

dfs(0,1)
rc = root_check(0,1,0)

print(total+rc)
