import sys
import heapq

heap = []

input = sys.stdin.readline
n = int(input())

l = []
for i in range(n):
    k, s, e = map(int, input().split())
    l.append([s, e])

l.sort()
ans = []

for i in l:
    start, end = i[0], i[1]
    while heap:
        if heap[0] <= start:
            heapq.heappop(heap)
        else:
            break
    heapq.heappush(heap,end)
    ans.append(len(heap))

result  = max(ans)

print(result)