##nomotone queue 를 이용한 문제 풀이
#큐를 이용하여 대기열생성 처음 부분은 따로 처리
from collections import deque


n , l = map(int,input().split())

A = list(map(int,input().split()))

monotone_que = deque()
if n == 1:
    print(A[0])
    exit()
for i in range(n):
    if i < l-1:
        if not monotone_que:
            monotone_que.append([A[i],i])
        else:
            while monotone_que:
                if monotone_que[-1][0] > A[i]:
                    monotone_que.pop()
                else:
                    break
            monotone_que.append([A[i],i])

    else:
        if monotone_que:
            if monotone_que[0][1] <= i-l:
                monotone_que.popleft()
        while monotone_que:
            if monotone_que[-1][0] > A[i]:
                monotone_que.pop()
            else:
                break
        monotone_que.append([A[i],i])
    print(monotone_que[0][0],end= " ")



