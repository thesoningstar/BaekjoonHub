n = int(input())
lst = list(map(int, input().split()))

lst.sort()
total = 0

for weight in lst:
    if total +1 < weight:
        break
    total += weight

result = total + 1

print(result)