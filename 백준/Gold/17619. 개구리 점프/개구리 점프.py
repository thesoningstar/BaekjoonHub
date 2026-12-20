import sys
input = sys.stdin.readline
sys.setrecursionlimit(100000)

n , q = map(int,input().split())
l = [list(map(int,input().split()))+[i+1] for i in range(n)]
p = [0 for i in range(n+1)]

l.sort()

s = l[0]
cnt = 0
for i in range(1,n):
    if s[1] >= l[i][0]:
        if s[1] < l[i][1]:
            s = l[i]
    else:
        s = l[i]
        cnt+=1
    p[l[i][-1]] = cnt

for i in range(q):
    a,b = map(int,input().split())

    if p[a] == p[b]:
        print(1)
    else:
        print(0)