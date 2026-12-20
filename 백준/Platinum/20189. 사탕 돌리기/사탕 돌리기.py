n,k,q = map(int,input().split())

l = [[]]

for i in range(n):
    temp = list(map(int,input().split()))
    l.append(temp)

cycle = 0
check = (l[1].count(1) == k)

for i in range(2,n+1):
    for j in l[i]:
        if i > j:
            cycle += 1

cycle += int(check)

if cycle > q:
    print(0)
else:
    print(1)