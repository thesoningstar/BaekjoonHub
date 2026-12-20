import sys

sys.setrecursionlimit(10**5)


def dfs(c_node, p_node):
    for node in graph[c_node]:
        if node == p_node: continue

        state_l[c_node] = not(state_l[c_node])
        step_l.append(node)

        dfs(node, c_node)

        state_l[node] = not (state_l[node])
        step_l.append(c_node)

        if state_l[node]:
            state_l[c_node] = not(state_l[c_node])
            step_l.append(node)

            state_l[node] = not (state_l[node])
            step_l.append(c_node)




n, a = map(int,input().split())

state_l = [0] + list(input())

for i in range(n+1):
    state_l[i] = (state_l[i] == "1")

graph = [[] for i in range(n+1)]


for i in range(n-1):
    u,v = map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

step_l = []

dfs(a, 0)

if state_l[a]:
    state_l[a] = not(state_l[a])
    step_l.append(graph[a][0])

print(len(step_l))
print(*step_l)


