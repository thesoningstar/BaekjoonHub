n, m, a, k = map(int,input().split())

b = a - k

worst = 0
best = 0

if n <= b:
    worst = n
else:
    worst =  b + 1
if b % m == 0:
    best = b//m + 1
else:
    best = b//m + 2
print(worst, best)