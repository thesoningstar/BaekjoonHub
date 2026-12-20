n = int(input())

l = list(map(int,input().split()))

cnt = 1
big = 1
for i in l[1:]:
    if i > cnt:
        cnt += 1
    else:
        cnt = i

    big = max(cnt,big)
print(big)