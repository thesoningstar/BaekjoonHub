def dynamic(start):
    global n , w
    for i in range(start,n):

        a[i+1] = min(b[i]+1, c[i]+1)

        if l[i][0] + l[i][1] <= w:
            a[i+1] = min(a[i+1],a[i]+1)
        if i > 0 and l[i-1][0]+l[i][0] <=w and l[i-1][1]+l[i][1] <= w:
            a[i+1] = min(a[i+1],a[i-1]+2)

        if i < n-1:
            b[i + 1] = a[i + 1] + 1
            c[i + 1] = a[i + 1] + 1
            if l[i+1][0] + l[i][0] <= w:
                b[i+1] = min(b[i+1], c[i] + 1)
            if l[i+1][1] + l[i][1] <= w:
                c[i+1] = min(c[i+1], b[i] + 1)


T = int(input())

for _ in range(T):
    n , w = map(int,input().split())
    temp = []
    temp.append(list(map(int, input().split())))
    temp.append(list(map(int, input().split())))
    l = []
    for i in range(n):
        l.append([temp[0][i],temp[1][i]])
    result = []
    a = [0]*(n+1)
    b = [0]*(n)
    c = [0]*(n)
    b[0] = c[0] = 1
    dynamic(0)
    result.append(a[n])
    if n > 1:
        if l[0][0]+l[-1][0] <= w and l[0][1] + l[-1][1] <= w:
            a[1] = 0
            b[1] = 1
            c[1] = 1
            dynamic(1)
            result.append(a[n-1]+2)

        if l[0][0]+l[-1][0] <= w:
            a[1] = 1
            b[1] = 2
            c[1] = 1 if l[0][1]+l[1][1] <= w else 2
            dynamic(1)
            result.append(c[n-1]+1)

        if l[0][1]+l[-1][1] <= w:
            a[1] = 1
            c[1] = 2
            b[1] = 1 if l[0][0]+l[1][0] <= w else 2
            dynamic(1)
            result.append(b[n-1]+1)

    print(min(result))
