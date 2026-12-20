import heapq



n = int(input())

parent = [0] + list(map(int,input().split()))
tree = [[]for i in range(n+1)]
for i in range(1,n):
    tree[parent[i]].append(i+1)
weight = [0]+list(map(int,input().split()))
hq = []
heapq.heappush(hq,[weight[1],1])
ans = []


while hq:
    w,cur_node = heapq.heappop(hq)
    ans.append(w)

    for node in tree[cur_node]:
        w = weight[node]
        heapq.heappush(hq,[w,node])

print(*ans,sep="\n")
