n = int(input())

lst = list(map(int, input().split()))

even_total = 0
odd_total = 0
for i in range(n):
    if i % 2 == 1:
        odd_total += lst[i]
    else:
        even_total += lst[i]

if n == 3 and even_total > odd_total:
    print(-1)
else:
    res =abs(even_total - odd_total)
    print(res)