import sys


n , m = map(int,input().split())

a = []
for i in range(n):
    a.append(int(input()))

a.sort()

ans = []
l = 0
r = 0
while r != len(a):
    temp = a[r] - a[l]
    if temp >= m:
        ans.append(temp)
    if temp < m:
        r +=1
    else:
        if l == r:
            r+=1
        l+=1


print(min(ans))
