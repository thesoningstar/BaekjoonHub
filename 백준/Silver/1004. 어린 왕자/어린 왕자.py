t = int(input())

for _ in range(t):
    x1,y1,x2,y2 = map(int, input().split())

    n = int(input())
    ans = 0
    for i in range(n):
        cx,cy,r = map(int,input().split())
        d = abs(x1 - cx) ** 2 + abs(y1 - cy) ** 2
        d2 = abs(x2 - cx) ** 2 + abs(y2 - cy) ** 2
        if d2 <= r**2 and d <= r**2 :
            continue
        if d2 <= r ** 2:
            ans += 1
        if d <= r**2:
            ans += 1


    print(ans)


