n = int(input())

cnt = 0

for i in range(8):
    if n & (1<<i):
        cnt += 1

print(cnt)