n, m = map(int, input().split())

price_l = [int(input()) for i in range(m)]
price_l.sort()

result = 0
a = 0
for i in range(m):

    use = m - i
    if n <= use:
        total = n * price_l[i]
    else:
        total = use * price_l[i]
    if total > result:
        result = total
        a = price_l[i]

print(a,result)