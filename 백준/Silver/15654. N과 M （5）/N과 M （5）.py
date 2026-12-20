
def recur(cnt,s):
    global n,m
    if cnt == m:
        print(*s)
    for i in range(n):
        if check[i]:
            continue
        check[i] = True
        recur(cnt+1,s +[l[i]])
        check[i] = False

n , m = map(int, input().split())
l = list(map(int,input().split()))
check = [False]*n
l.sort()
recur(0,[])