n, m = map(int, input().split())

price6_lst = []
price1_lst = []

for i in range(m):
    a,b = map(int,input().split())
    price6_lst.append(a)
    price1_lst.append(b)

price6 = min(price6_lst)
price1 = min(price1_lst)
res = 0

if n < 6:
    if price6 < price1 * n:
        res = price6
    else:
        res = price1 * n

elif price1*6 <= price6:
    res = price1 * n
else:
    res =  price6 * (n // 6)

    if price1 * (n % 6) > price6:
        res += price6
    else:
        res += price1 * (n % 6)

print(res)