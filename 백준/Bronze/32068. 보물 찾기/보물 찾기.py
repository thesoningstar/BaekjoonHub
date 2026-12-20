t = int(input())

for _ in range(t):
    l,r,s = map(int,input().split())

    d1 = abs(l - s)
    d2 = abs(r - s)

    if d1 < d2:
        res = d1*2+1
    else:
        res = d2*2

    print(res)




