from collections import deque

def bfs():
    global f,s,g,u,d
    que = deque()
    que.append([s, 0])
    visit[s] = True

    while que:
        cur, step = que.popleft()

        if cur == g:
            return step
        temp_l = [cur + u, cur - d]

        for temp in temp_l:
            if temp <= 0 or temp > f:
                continue
            elif visit[temp]:
                continue
            que.append([temp,step+1])
            visit[temp] = True

    return -1
f,s,g,u,d = map(int,input().split())

visit = [False]*(f+1)

res = bfs()

if res == -1:
    print("use the stairs")
else:
    print(res)