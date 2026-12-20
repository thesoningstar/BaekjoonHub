n = int(input())
m = int(input())

l = list(map(int,input().split()))

l.sort()

s = 0
e = n-1

cnt = 0

while s<e:
    temp = l[s] + l[e]
    if temp == m:
        cnt += 1
        s+=1
    if temp < m:
        s +=1
    else:
        e -=1
print(cnt)
