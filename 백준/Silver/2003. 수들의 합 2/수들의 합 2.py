n, m = map(int,input().split())
l = list(map(int,input().split()))

if n == 1:
    if l[0] == m:
        print(1)
    else:
        print(0)
    exit()
left = 0
right = 0
s = l[left]
cnt = 0
while True:
    if m == s:
        cnt += 1
    if s <= m:
        right += 1
        if right > n-1:
            break
        s += l[right]
    else:
        if left == right:
            right += 1
            if right > n - 1:
                break
            s += l[right]
        else:
            s -= l[left]
            left += 1

print(cnt)
