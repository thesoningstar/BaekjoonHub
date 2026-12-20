n,m = map(int,input().split())

for _ in range(m):
    lst= list(map(int, input().split()))
    neg = []
    pos = []
    zero = True
    if n == 1:
        print(lst[0])
        continue
    for data in lst:
        if data < 0:
            neg.append(data)
        elif data > 0:
            pos.append(data)
        else:
            zero = True
    neg.sort()
    if len(neg) % 2 == 1:
        neg.pop()
    if pos == [] and neg == []:
        print(0)
    else:
        pos = pos + neg
        res = pos[0]
        for i in range(1,len(pos)):
            res *= pos[i]
        print(res)
