from collections import deque
import sys

t = int(input())

for i in range(t):
    n, m = map(int, input().split())
    que = deque(list(map(int, sys.stdin.readline().split())))
    cnt = 0
    while que:
        best = max(que)
        front = que.popleft()
        m -= 1 
        if best == front:
            cnt += 1 
            if m < 0: 
                print(cnt)
                break
        else:
            que.append(front) 
            if m < 0 :
                m = len(que) - 1
