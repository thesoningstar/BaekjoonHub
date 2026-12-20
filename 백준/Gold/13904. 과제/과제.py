import heapq as hq


n = int(input())
days = [[] for _ in range(1001)]
for i in range(n):
    day,point = map(int, input().split())
    days[day].append(point)
heap = []
ans_p = 0

for day in range(1000, 0,-1):
    if days[day]:
        for point in days[day]:
            hq.heappush(heap,-point)
    if heap:
        ans_p += -hq.heappop(heap)
print(ans_p)