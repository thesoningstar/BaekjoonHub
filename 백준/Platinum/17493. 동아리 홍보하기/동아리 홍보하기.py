def dfs_stack(start):
    global total
    stack = [(start, 0, 0)]
    parent[start] = 0
    while stack:
        u, p, phase = stack.pop()
        if phase == 0:
            if state[u]: 
                continue
            state[u] = True
            stack.append((u, p, 1))
            for v in graph[u]:
                if v == p or state[v]:
                    continue
                parent[v] = u
                stack.append((v, u, 0))
        else:
            has_child_ret1 = False
            has_any_non_neg2 = False
            for v in graph[u]:
                if v == p:
                    continue
                t = ret[v]
                if t == -2:
                    continue
                has_any_non_neg2 = True
                if t == 1:
                    has_child_ret1 = True
            if not has_any_non_neg2:
                ret[u] = 1
            elif has_child_ret1:
                check[u] = True
                total += 1
                ret[u] = -1
            else:
                ret[u] = -2
# 입력 및 그래프 구성
n, m = map(int, input().split())
total = 0
graph = [[] for _ in range(n+1)]
state = [False]*(n+1)
check = [False]*(n+1)
ret = [None]*(n+1)
parent = [0]*(n+1)

for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# 메인 루프
for node in range(1, n+1):
    if state[node]:
        continue
    if not graph[node]:
        total += 1
        state[node] = True
        ret[node] = 1
        continue
    dfs_stack(node)
    if ret[node] == 1:      # 루트 보정
        total += 1

print(total)
