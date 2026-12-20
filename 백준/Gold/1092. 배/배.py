# 그리디 알고르즘
from collections import deque
import sys
n = int(input())
weight_limit = list(map(int,sys.stdin.readline().split()))

k = int(input())
box_weight = list(map(int,sys.stdin.readline().split()))

weight_limit.sort(reverse = True)
box_weight.sort(reverse  = True)


time = 0
# 예외처리
f = 0
for i in box_weight:
    if weight_limit[0] < i:
        f = 1
        break
if f == 1:
    print(-1)
else:
    while len(box_weight) != 0:
        for i in weight_limit:
            for j in box_weight:
                if i >= j:
                    box_weight.remove(j)
                    break
        time+=1
    print(time)




