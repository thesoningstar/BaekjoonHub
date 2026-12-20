n = int(input())
lst = list(map(int, input().split()))

total = 0
for i in range(n):
    for j in range(n):
        d = abs(lst[i] - lst[j])
        total += d
print(total)