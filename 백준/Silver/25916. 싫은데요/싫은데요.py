n, m = map(int, input().split())
lst = list(map(int, input().split())) + [0]

low, high = 0,0
total = lst[high]
res_l = [0]

if total <= m:
    res_l.append(total)

while high < n:
    if low == high:
        high += 1
        total += lst[high]
    elif total > m:
        total -= lst[low]
        low += 1
    else:
        high += 1
        total += lst[high]

    if total <= m:
        res_l.append(total)

print(max(res_l))
