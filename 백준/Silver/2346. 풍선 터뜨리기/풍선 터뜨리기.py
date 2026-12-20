from collections import deque


n = int(input())

balloon = list(map(int,input().split()))

que = deque()

for i in range(1,n+1):
    que.append([i,balloon[i-1]])

result = []

while que:
    temp = que[0]
    result.append(temp[0])
    t = temp[1]
    que.popleft()
    if len(que) == 0:
        break
    if t > 0:
        for i in range(t-1):
            que.append(que[0])
            que.popleft()
    else:
        for i in range(-t):
            que.appendleft(que[-1])
            que.pop()
for i in result:
    print(i,end = " ")
