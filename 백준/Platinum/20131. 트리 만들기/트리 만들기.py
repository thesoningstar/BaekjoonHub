import heapq as hq


heap = []

n = int(input())
cnt_l = [0]*(n+1)
l = list(map(int,input().split()))

for i in l:
    cnt_l[i] += 1

for i in range(1,n+1):
    if cnt_l[i] == 0:
        hq.heappush(heap,-i)

graph = [[1,l[-1]]]
for i in range(n-2):
    node = l[i]
    c_node = -hq.heappop(heap)
    cnt_l[node] -= 1
    if cnt_l[node] == 0:
        hq.heappush(heap, -node)
    if c_node < node:
        c_node, node = node, c_node
    graph.append([node, c_node])

graph.sort()

for a,b in graph:
    print(a,b)