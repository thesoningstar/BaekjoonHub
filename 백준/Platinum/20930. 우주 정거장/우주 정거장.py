def find(x):
    if x == p[x][0]:
        return x
    x = find(p[x][0])
    return x

def union(x,y):
    x = find(x)
    y = find(y)
    if x == y:
        return
    else:
        if p[x][1] > p[y][1]:
            p[y][0] = p[x][0]
            p[x][1] += p[y][1]
        else:
            p[x][0] = p[y][0]
            p[y][1] += p[x][1]

def int_move(x):
    x = int(x)
    return x

def xy_union(pos):
    s = pos[0]
    for i in range(1, n):
        if s[1] >= pos[i][0]:
            union(s[-1], pos[i][-1])
            if s[1] < pos[i][1]:
                s = pos[i]
        else:
            s = pos[i]
import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)
n,q = map(int,input().split())

l = [list(map(int_move,input().split()))+[i+1] for i in range(n)]

p = [[i,1] for i in range(n+1)]

x_pos = []
y_pos = []

for i in l:
    def swap(a,b):
        return [a,b] if a<b else [b,a]
    x  = swap(i[0],i[2]) + [i[-1]]
    y  = swap(i[1],i[3])+ [i[-1]]
    x_pos.append(x)
    y_pos.append(y)

x_pos.sort()
y_pos.sort()

xy_union(x_pos)
xy_union(y_pos)

for _ in range(q):
    a,b = map(int,input().split())
    if find(a) == find(b):
        print(1)
    else:
        print(0)


