import sys
input = sys.stdin.readline

def find_color(cur):
    k = []
    for node in graph[cur]:
        k.append(color_list[node])
    k.sort()
    color = 1
    for i in k:
        if color == i:
            color+=1
    return color


n,m = map(int,input().split())

graph = [[]for i in range(n+1)]

for i in range(m):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

color_list = [0]*(n+1)



for i in range(1,n+1):
    temp = find_color(i)
    color_list[i] = temp
print(*color_list[1:])
