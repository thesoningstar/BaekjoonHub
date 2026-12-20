l = []
r = []
u = []
d = []

n = int(input())

for i in range(n):
    x,y,di = input().split()
    x,y = map(int,[x,y])
    if di == "L":
        l.append(x)
    elif di == "R":
        r.append(x)
    elif di == "U":
        u.append(y)
    elif di == "D":
        d.append(y)

if not(r and l and d and u):
    print("Infinity")
else:
    l.sort()
    r.sort()
    d.sort()
    u.sort()
    lr_bound =  l[0] - r[-1] - 1
    ud_bound =  d[0] - u[-1] - 1

    ans = lr_bound * ud_bound
    print(ans)
