import heapq

jewerly = []
bag = []

n , k  = map(int,input().split())

for i in range(n):
    jewerly.append(list(map(int,input().split())))

for i in range(k):
    bag.append(int(input()))

jewerly.sort(reverse=True)
bag.sort()

ans = 0
heap = []
for i in bag:
    while jewerly != []:
        if i >=jewerly[-1][0]:
            heapq.heappush(heap,-jewerly[-1][1])
            jewerly.pop()
        else:
            break
    if heap != []:
        ans += -heap[0]
        heapq.heappop(heap)


print(ans)