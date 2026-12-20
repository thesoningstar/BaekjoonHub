def find(x):
    if x == p[x]:
        return x
    x = find(p[x])
    return x
def find_stack(x):
    s = [x]
    t = 0
    while len(s) != 0 :
        if s[-1] == p[s[-1]]:
            t = s[-1]
            break
        else:
            s.append(p[s[-1]])
    while s :
        p[s.pop()] = t

    return t

def union(x,y):
    x = find_stack(x)
    y = find_stack(y)
    if x == y :
        return
    else:
        p[x] = y
import sys

input = sys.stdin.readline


n , q_n = map(int,input().split())


node_p = [0]*(n+1)

p = [i for i in range(n+1)]

for i in range(n-1):
    node_p[i+2] = int(input())

q  = []

for i in range(n+q_n-1):
    q.append(list(map(int,input().split())))
q.reverse()
result = []
for que in q:
    if que[0] == 0:
        union(que[1],node_p[que[1]])
    else:
        if find_stack(que[1]) == find_stack(que[2]):
            result.append("YES")
        else:
            result.append("NO")
result.reverse()
for i in result:
    print(i)
