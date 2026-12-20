import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

root = [i for i in range(300001)]
size = [1 for i in range(300001)]

def Find(x):
    if x == root[x]:
        return x
    root[x] = Find(root[x])
    return root[x]

def Union(x,y):
    x = Find(x)
    y = Find(y)
    if x == y:
        return x
    if size[x] > size[y]:
        root[y] = x
        size[x] += size[y]
        return x
    else:
        root[x] = y
        size[y] += size[x]
        return y

n , l = map(int,input().split())


for i in range(n):
    a,b  = map(int,input().split())
    if a < b:
        a,b = b,a
    x = Union(a,b)
    if size[x] > 0:
        print("LADICA")
        size[x]-=1
    else:
        print("SMECE")
