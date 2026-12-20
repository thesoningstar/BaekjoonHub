n, k = map(int,input().split())


l = list(range(1,n+1))

for i in range(k):
    a,b = map(int,input().split())
    a -= 1
    b -= 1
    l[a],l[b] = l[b],l[a]

print(*l)