
def dfs(c_node, distance, depth):
    global total
    if depth == k:
        return distance

    a = dfs(c_node * 2, distance+edge[c_node * 2], depth + 1)
    b = dfs(c_node * 2 + 1, distance+edge[c_node * 2 + 1], depth + 1)
    # print(a,b)
    total += max(a,b) - min(a,b)

    return max(a,b)

k = int(input())
edge = [0, 0] + list(map(int, input().split()))
total = sum(edge)

dfs(1,0,0)

print(total)

