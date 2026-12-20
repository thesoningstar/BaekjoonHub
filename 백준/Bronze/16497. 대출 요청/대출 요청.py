n = int(input())


days = [0]*32


for _ in range(n):
    s, e = map(int, input().split())

    for i in range(s,e):
        days[i] += 1


k = int(input())


if max(days) > k:
    print(0)
else:
    print(1)
