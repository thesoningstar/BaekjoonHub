n = int(input())

cnt = 0 

for a in range(1,500+1):
    for b in range(1, 500+1):
        if a*a == b*b + n:
            cnt += 1
print(cnt)