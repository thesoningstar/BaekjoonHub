n = int(input())
a = list(map(int, input().split()))


s = sum(a) // n


for i in range(len(a)):
    a[i] -= s

cnt = 0
total = 0

for i in range(n):
    total += a[i]
    cnt += abs(total)

print(cnt)

