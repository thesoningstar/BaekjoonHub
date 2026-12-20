n, k = map(int,input().split())

l = [list(map(int,input().split())) for i in range(n)]

t = []
if k == 1:
    for i in range(n):
        shelter = l[i]
        d_l = []
        for j in range(n):
            home = l[j]
            d = abs(shelter[0] - home[0]) + abs(shelter[1] - home[1])
            d_l.append(d)
        big = max(d_l)
        t.append(big)

elif k == 2:
    for i in range(n-1):
        for j in range(i+1,n):
            shelter1 = l[i]
            shelter2 = l[j]
            d_l = []
            for m in range(n):
                home = l[m]
                d1 = abs(shelter1[0] - home[0]) + abs(shelter1[1] - home[1])
                d2 = abs(shelter2[0] - home[0]) + abs(shelter2[1] - home[1])
                d_l.append(min(d1,d2))
            big = max(d_l)
            t.append(big)

else:
    for i in range(n):
        for j in range(i+1,n):
            for m in range(j+1,n):
                shelter1 = l[i]
                shelter2 = l[j]
                shelter3 = l[m]  
                d_l = []
                for o in range(n):
                    home = l[o]
                    d1 = abs(shelter1[0] - home[0]) + abs(shelter1[1] - home[1])
                    d2 = abs(shelter2[0] - home[0]) + abs(shelter2[1] - home[1])
                    d3 = abs(shelter3[0] - home[0]) + abs(shelter3[1] - home[1])
                    d_l.append(min(d1,d2,d3))
                big = max(d_l)
                t.append(big)
res = min(t)
print(res)