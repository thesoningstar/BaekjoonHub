n = int(input())

cnt = 0

for a in range(1,n+1):
    for b in range(a,n+1):
        c = n - a - b
        if b > c:
            break
        if a + b > c:
            cnt += 1
print(cnt)