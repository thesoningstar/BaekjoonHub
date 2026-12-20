n, x = map(int,input().split())

a = list(map(int,input().split()))
b = list(map(int,input().split()))

w = 0
f = False
for i in range(n):
    w += b[i]
    if w < a[i]:
        f = True
if f:
    print(-1)
else:
    res = (w-a[-1])//x
    print(res)