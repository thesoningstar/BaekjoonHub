n, m, x = map(int,input().split())

f = False
for i in range(1, m+1):
    if x % i == 0 and x//i <= n:
        f = True
        print(1)
        print(0,0,x//i,i)
        break
if not f:
    print(2)
    p1 = (0, 0, x//m, m)
    p2 = (x//m,0, x//m+1,x%m)
    print(*p1)
    print(*p2)