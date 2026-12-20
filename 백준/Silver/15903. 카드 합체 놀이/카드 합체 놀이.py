import heapq

n, m = map(int,input().split())
heap = list(map(int,input().split()))

heapq.heapify(heap)

for i in range(m):
    a = heapq.heappop(heap)
    b = heapq.heappop(heap)
    c = a + b
    heapq.heappush(heap,c)
    heapq.heappush(heap,c)

print(sum(heap))