import sys 
sys.setrecursionlimit(10**5)

def find(x):
    if parent[x] == x :
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp


def union(a,b):
    a = find(a)
    b = find(b)
    if a == b:
        return
    parent[a] = b

n, m = map(int,input().split())

parent = list(range(n+1))

for i in range(m):
    a, b = map(int,input().split())
    union(a,b)

l = list(map(int,input().split()))

move_cnt = 0

for i in range(1,n):
    if find(l[i-1]) != find(l[i]):
        move_cnt += 1
print(move_cnt)