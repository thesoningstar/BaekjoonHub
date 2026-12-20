from collections import deque

def bfs(start_node):
    que = deque()
    que.append([0, start_node])
    visit[start_node] = True
    last_step = 0
    while que:
        step, c_node = que.popleft()
        last_step = max(last_step,step)
        for node in graph[c_node]:
            if visit[node]: continue
            que.append([step+1, node])
            visit[node] = True
    return last_step


k = int(input())

city_lst = []
for _ in range(k):
    n, m = map(int, input().split())
    graph = [[]for i in range(n+1)]
    for i in range(m):
        a,b = map(int,input().split())
        graph[a].append(b)
        graph[b].append(a)
    dis_lst = []
    for node in range(1,n+1):
        visit = [False]*(n+1)
        dis_lst.append(bfs(node))
    city_lst.append(min(dis_lst))

city_lst.sort(reverse = True )

res = city_lst[0]
for i in range(1,k,2):
    res= max(city_lst[i]+(i+1)//2,res)
print(res)