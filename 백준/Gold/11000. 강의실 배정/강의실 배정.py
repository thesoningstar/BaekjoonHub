import heapq

n = int(input())

max_class_room = 1

s = []
que = []

for i in range(n):
    s.append(list(map(int,input().split())))

s.sort(key= lambda x: x[0])

heapq.heappush(que,s[0][1])

for i in s[1:]:

    if que[0] <= i[0]:
        heapq.heappop(que)
        heapq.heappush(que,i[1])
    else:
        heapq.heappush(que,i[1])
    max_class_room = max(max_class_room,len(que))
print(max_class_room)