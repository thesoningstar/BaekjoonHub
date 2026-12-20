# 실수하는 누적합을 구해서 풀이 끝!

import sys


n = int(input())

piano_score = list(map(int,input().split()))



prefix_sum = [0]

for i in range(n-1):
    if piano_score[i] > piano_score[i+1]:
        prefix_sum.append(prefix_sum[-1]+1)
    else:
        prefix_sum.append(prefix_sum[-1])
q = int(input())
for _ in range(q):
    x,y = map(int,sys.stdin.readline().split())
    print(prefix_sum[y-1]- prefix_sum[x-1])

