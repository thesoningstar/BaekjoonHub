import sys
input = sys.stdin.readline

sys.setrecursionlimit(10**5)  # 안전하게 설정
n = int(input())

tree = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    u, v, d = map(int, input().split())
    tree[u].append((v, d))
    tree[v].append((u, d))

tree_dp = [0] * (n + 1)     # 서브트리 크기 저장
ans = [0] * (n + 1)         # 각 노드가 루트일 때 거리합
total = 0                   # 루트 1 기준 거리합

def make_dp_stack(root):
    stack = [(root, 0)]
    post_order = []

    while stack:
        node, parent = stack.pop()
        post_order.append((node, parent))
        for neighbor, _ in tree[node]:
            if neighbor != parent:
                stack.append((neighbor, node))

    for node, parent in reversed(post_order):
        tree_dp[node] = 1
        for neighbor, _ in tree[node]:
            if neighbor != parent:
                tree_dp[node] += tree_dp[neighbor]

def total_bfs_stack(root):
    global total
    stack = [(root, 0)]

    while stack:
        node, parent = stack.pop()
        for neighbor, weight in tree[node]:
            if neighbor != parent:
                total += tree_dp[neighbor] * weight
                stack.append((neighbor, node))

def bfs_stack(root, initial_total):
    stack = [(root, 0, initial_total)]

    while stack:
        node, parent, cur_total = stack.pop()
        ans[node] = cur_total
        for neighbor, weight in tree[node]:
            if neighbor != parent:
                new_total = cur_total - weight * tree_dp[neighbor] + weight * (n - tree_dp[neighbor])
                stack.append((neighbor, node, new_total))

make_dp_stack(1)
total_bfs_stack(1)
bfs_stack(1, total)

for res in ans[1:]:
    print(res)
