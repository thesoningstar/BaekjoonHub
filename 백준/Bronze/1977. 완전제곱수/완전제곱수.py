m = int(input())
n= int(input())

l = []

k = 1
while True:
    temp = k**2
    if m <= temp <= n:
        l.append(temp)
    if n <temp :
        break
    k+=1

if len(l) == 0:
    print(-1)
else:
    print(sum(l))
    print(l[0])
