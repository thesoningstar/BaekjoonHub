import sys
sys.setrecursionlimit(10**5)
n,m = map(int,input().split())

P = [[] for _ in range(n+1)]


check = [False]*2001
result = 0
def dfs(node,cnt):
    global result
    if check[node]:
        return
    if cnt == 5:
        print(1)
        exit()
    check[node] = True
    for i in P[node]:
        dfs(i,cnt+1)
    check[node] = False

for i in range(m):
    a,b = map(int,input().split())
    P[a].append(b)
    P[b].append(a)

for i in range(n):
    dfs(i,1)
print(0)




