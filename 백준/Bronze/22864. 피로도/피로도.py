a, b, c, m = map(int, input().split())

p = 0
work = 0
for i in range(24):
    if p + a <= m:
        work += b
        p += a
    else:
        p -= c
        if p < 0 : p = 0
print(work)
