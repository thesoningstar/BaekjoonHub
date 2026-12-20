n = int(input())
st = input()

l = []
for i in st:
    l.append((i == "W"))

res = []

if l[-1] == False:
    for i in range(n-1, 0, -1):
        if l[i]== True and l[i-1] == False:
            res.append(i-1)
            for j in range(i,n):
                l[j] = not(l[j])
            break

if not(l[-1]) :
    print(-1)

else:
    cnt = 0
    for i in range(n-1,-1,-1):
        if not l[i] and cnt % 2 == 0:
            cnt+=1
            res.append(i)
        elif l[i] and cnt % 2 == 1:
            cnt += 1
            res.append(i)
    cnt = len(res)
    print(cnt)
    res.reverse()
    for i in res:
        print(i+1)



