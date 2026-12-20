from collections import deque


n = int(input())

que = deque()

l = list(map(int,input().split()))

visit = {}
start = 0


que.append([start,0])
visit[start] = True
res = -1

while que:
    cur, cnt = que.popleft()
    if cur == n-1:
        res = cnt
    for i in range(1, l[cur]+1):
        next = cur + i
        if next > n-1:
            continue
        elif next in visit:
            continue

        que.append([next, cnt+1])
        visit[next] = True


print(res)