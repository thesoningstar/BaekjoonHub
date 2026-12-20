n = int(input())

l = list(map(int,input().split()))

total = 0
for i in range(n-1):
    big = max(l)
    big_idx = l.index(big)

    if big_idx == 0:
        total += l[big_idx] - l[big_idx+1]
    elif big_idx == len(l)-1:
        total += l[big_idx] - l[big_idx-1]
    else:
        total += l[big_idx] - max(l[big_idx-1],l[big_idx+1])

    l.pop(big_idx)

print(total)


