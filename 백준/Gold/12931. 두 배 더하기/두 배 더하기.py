n = int(input())
lst = list(map(int,input().split()))

total = 0
while True:
    for i in range(n):
        if lst[i] % 2 == 1:
            lst[i] -= 1
            total += 1
    if sum(lst) == 0: break
    for i in range(n):
        lst[i] //= 2
    total += 1
print(total)
