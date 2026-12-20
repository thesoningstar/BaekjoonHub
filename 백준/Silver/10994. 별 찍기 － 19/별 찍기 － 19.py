def re(k,r,c):
    if k < 1: return

    for i in range(k):
        l[r][c+i] = l[r+k-1][c+i] = l[r+i][c] = l[r+i][c+k-1] = "*"

    re(k-4,r+2,c+2)

n = int(input())
cnt = n*4-3

l = [[" "]*cnt for i in range(cnt)]
re(cnt,0,0)

for i in range(cnt):
    print(*l[i],sep = "")