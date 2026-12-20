from collections import deque


n, k = map(int,input().split())

que = deque()

for i in range(1,n+1):
    que.append(i)

while len(que) != 1:
    if len(que) >= k:
        que.append(que.popleft())
        for i in range(k-1):
            que.popleft()
    else:
        break

print(que[0])