d = []

n, p  = map(int,input().split())
k = 0
d.append(n)
while True:
    temp = d[-1]
    temp = str(temp)
    k = 0
    for i in temp:
        k += int(i)**p

    if k in d:
        d.append(k)
        break
    d.append(k)
result = len(d[:d.index(k)])
print(result)