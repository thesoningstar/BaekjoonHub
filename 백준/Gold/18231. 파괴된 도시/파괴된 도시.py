n ,m = map(int,input().split())
graph = [[]for i in range(n+1)]
for i in range(m):
    a, b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

k = int(input())

fire_citi = list(map(int,input().split()))
fire_citi.sort()

result = []
for i in range(1,n+1):
    flag = False
    if i in fire_citi:
        for node in graph[i]:
            if node not in fire_citi:
                flag = True
        if not flag:
            result.append(i)

check_citi = []
for i in result:
    check_citi.append(i)
    for node in graph[i]:
        check_citi.append(node)
check_citi = list(set(check_citi))
check_citi.sort()

if check_citi == fire_citi:
    print(len(result))
    print(*result)
else:
    print(-1)