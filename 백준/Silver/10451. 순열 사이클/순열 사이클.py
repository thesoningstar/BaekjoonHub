t = int(input())

int_n = lambda x : int(x) - 1

for _ in range(t):
    n = int(input())
    graph = list(map(int_n,input().split()))
    visit = [False]*(n)
    cnt = 0
    for i in range(n):
        if visit[i] == False:
            cnt+=1
            start = graph[i]
            visit[start] = True
            end = i
            while start != end:
                start = graph[start]
                visit[start] = True
                
    print(cnt)
