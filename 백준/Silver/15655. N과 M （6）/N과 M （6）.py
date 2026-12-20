
def recur(idx,cnt,s):
    global n,m
    if cnt == m:
        print(*s)
    for i in range(idx+1,n):
        if check[i]:
            continue
        check[i] = True
        recur(i,cnt+1,s +[l[i]])
        check[i] = False
n , m = map(int, input().split())

l = list(map(int,input().split()))
# l = list(set(l))
l.sort()

check = [False]*(n+1)

recur(-1,0,[])