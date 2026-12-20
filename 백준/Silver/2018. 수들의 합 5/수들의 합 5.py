n = int(input())

cnt = 0
l = 0
r = 0
s = 0
while l <= n and r <= n:
    if s == n:
        cnt += 1
        r+=1
        s+=r
    if n > s:
        r += 1
        s += r
    elif n < s:
        s -= l
        l += 1

print(cnt)