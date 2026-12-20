import sys
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
def find(x):
    if parent[x] == x:
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp

def union(a,b):
    a = find(a)
    b = find(b)
    if a == b: return

    if rank[a] < rank[b]:
        parent[a] = b
        rank[b] += rank[a]
    else:
        parent[b] = a
        rank[a] += rank[b]
def friend(a, b):
    a = find(a)
    b = find(b)
    return max(rank[a],rank[b])
t = int(input())
for _ in range(t):
    n = int(input())
    d = {}
    cnt = 0
    parent = list(range(n*2))
    rank = [1]*(n*2)
    for i in range(n):
        a,b = input().split()
        if a not in d:
            d[a] = cnt
            cnt += 1
        if b not in d:
            d[b] = cnt
            cnt += 1

        p1, p2 = d[a], d[b]
        union(p1,p2)

        ans = friend(p1,p2)
        print(ans)