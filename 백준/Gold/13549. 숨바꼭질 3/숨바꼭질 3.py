from collections import deque

a, k = map(int,input().split())

que = deque()
#방문 여부를 딕셔너리로 표현
visit = {}

que.append([a, 0])
visit[a] = True

while que:
    num, cnt = que.popleft()

    if num == k:
        print(cnt)
        break

    if 0 < num*2 <= 100000 and num*2 not in visit:
        que.appendleft([num*2,cnt])
        visit[num*2] = True

    temp_l = [num-1, num+1]
    for cur in temp_l:
        if cur < 0 or cur > 100001:
            continue
        if cur in visit:
            continue

        que.append([cur,cnt+1])
        visit[cur] = True
