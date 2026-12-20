n = int(input())


num = 0
for i in range(40):
    if n & (1<<i):
        num += 3**i

print(num)
