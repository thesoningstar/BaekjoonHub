import heapq

hp = []

n = int(input())

for i in range(n):
    l = list(map(int,input().split()))
    for j in l:
        if len(hp) < n:
            heapq.heappush(hp, j)
        else:
            if hp[0] < j:
                heapq.heappop(hp)
                heapq.heappush(hp,j)
print(hp[0])


