def dfs(exe,visit,depth):
    if depth == n:
        k = 0
        for i in range(n-1):
            k += abs(exe[i]- exe[i+1])
        result.append(k)
        return
    for i in range(n):
        if i in visit: continue
        dfs(exe+[lst[i]], visit+[i], depth+1 )

n = int(input())
lst = list(map(int, input().split()))

result = []
dfs([],[],0)

res = max(result)
# print(result)
print(res)


