graph = []
check = [False]*1000001
n = int(input())

l = list(map(int,input().split()))
for i in range(n):
    graph.append([l[i],i])

graph.sort()
r = 0
for i in range(n):
    if check[i]: continue
    c = 0
    k = i
    while not check[k]:
        check[k] = True
        r += graph[k][0]
        c+=1
        k = graph[k][1]

    r +=  min(graph[0][0]*(c+1)+graph[i][0] , graph[i][0]*(c-2))
print(r)

