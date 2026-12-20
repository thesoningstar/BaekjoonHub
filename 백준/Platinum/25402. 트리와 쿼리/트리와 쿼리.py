import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)
def find(x):
    if x == parent[x]:
        return x
    parent[x] = find(parent[x])
    return parent[x]

def union(a,b):
    a = find(a)
    b = find(b)
    if a == b :
        return
    if wight[a] > wight[b]:
        wight[a] += wight[b]
        wight[b] = 0
        parent[b] = a
    else:
        wight[b] += wight[a]
        wight[a] = 0
        parent[a] = b

def dfs(n,p2):
    p[n] = p2
    for i in graph[n]:
        if i == p2:
            continue
        dfs(i,n)

p = [0]*250001
graph = [[] for i in range(250001)]
n = int(input())

for i in range(n-1):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

# dfs(1,-1)
stack = [1]
while stack:
    cur = stack.pop()
    for i in graph[cur]:
        if i == p[cur]:
            continue
        p[i] = cur
        stack.append(i)

q = int(input())
check = [False]*(n+1)
c = [False]*(n+1)
parent = list(range(n+1))
wight = [1]*(n+1)


# 초기화에 너무 많은 시간이 걸리나???
for _ in range(q):
    l = list(map(int,input().split()))
    cnt = 0
    l_2 = l[1:]
    for i in l_2:
        check[i] = True

    for i in l_2:
        if i == 1:
            continue
        if check[p[i]]:
            union(i,p[i])

    for i in l_2:
        w = wight[i]
        if w == 1:
            continue
        cnt += (w-1)*(w)//2

    for i in l_2:
        wight[i] = 1
        check[i] = False
        c[i] = False
        parent[i] = i

    print(cnt)
