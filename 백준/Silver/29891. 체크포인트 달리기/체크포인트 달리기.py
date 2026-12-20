n, k = map(int,input().split())

l1 = []
l2 = []

for i in range(n):
    a = int(input())
    if a > 0:
        l1.append(a)
    else:
        l2.append(-a)

l1.sort(reverse = True)
l2.sort(reverse = True)

total = 0

for i in range(len(l1)):
    if i % k == 0:
        total += l1[i]*2
for i in range(len(l2)):
    if i % k == 0:
        total += l2[i]*2

print(total)

