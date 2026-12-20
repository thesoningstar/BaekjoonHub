n = int(input())
lst = list(map(int, input().split()))

lst.sort()
total = 0

for i in range(n//2):
    total += (lst[-1-i] - lst[i])
if n % 2 == 1:
    total += lst[n//2]
else:
    total += lst[n//2 -1 ]
print(total)
