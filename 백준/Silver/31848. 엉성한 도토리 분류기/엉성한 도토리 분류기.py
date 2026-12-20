n  = int(input())
a = list(map(int,input().split()))
m = int(input())
b = list(map(int,input().split()))

for i in range(n):
    a[i] += (i)


b_idx = []

for i in range(m):
    b_idx.append([b[i],i])
b_idx.sort()
l = []
l.append([a[0],0])
for i in range(1, n):
    if l[-1][0] < a[i]:
        l.append([a[i],i])

p = 0
res = []
for i in range(m):
    num, idx = b_idx[i]
    while a[p] < num:
        p += 1
    res.append([idx,p+1])

res.sort()

for idx,num in res:
    print(num, end = " ")





