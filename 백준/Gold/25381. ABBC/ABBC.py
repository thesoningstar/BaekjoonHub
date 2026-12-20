from collections import deque

lst = list(input())
que = deque()
for i in range(len(lst)):
    if lst[i] == "B":
        que.append(i)
# print(que)
cnt = 0
for i in range(len(lst)):
    if lst[i] == "C":
        if que and que[0] < i:
            que.popleft()
            cnt += 1
for i in range(len(lst)-1,-1,-1):
    if lst[i] == "A":
        if que and que[-1] > i:
            que.pop()
            cnt += 1
print(cnt)