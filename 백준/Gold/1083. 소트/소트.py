n = int(input())
l = list(map(int,input().split()))
k = int(input())

idx = 0
while k != 0 and idx != n:
    big_idx = idx
    for i in range(idx,idx + k+1):
        if i == n :
            break
        if l[big_idx] < l[i]:
            big_idx = i
    for i in range(big_idx,idx,-1):
        l[i], l[i-1] = l[i-1], l[i]
        k-=1
    idx += 1

print(*l)