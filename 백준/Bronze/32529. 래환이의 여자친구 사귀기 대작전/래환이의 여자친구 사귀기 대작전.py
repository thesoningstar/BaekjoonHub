n, m = map(int,input().split())
lst = list(map(int, input().split()))

total = sum(lst)
if total < m:
    res = -1
else:
    day = 0
    for i in lst:
        total -= i
        if m > total:
            break
        day += 1
    res = day + 1
print(res)
