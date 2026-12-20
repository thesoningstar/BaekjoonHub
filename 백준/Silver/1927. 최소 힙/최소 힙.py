import heapq
import sys
input = sys.stdin.readline
hq = []

n = int(input())
for _ in range(n):
    k = int(input())
    if k == 0:
        if len(hq) == 0:
            print(0)
        else:
            print(hq[0])
            heapq.heappop(hq)
    else:
        heapq.heappush(hq,k)

