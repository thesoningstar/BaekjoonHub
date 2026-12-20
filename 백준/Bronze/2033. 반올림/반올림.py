l = list(map(int,input()))

for i in range(len(l)-1,0,-1):
    if 4 < l[i]:
        l[i-1] += 1
    l[i] = 0


print(*l,sep="")