m, n = map(int,input().split())

lst = [list(input()) for i in range(5*m + 1)]

# print(*lst , sep="\n")
cnt_l = [0]*5
for r in range(m):
    for c in range(n):
        r2 = 1 + r*5
        c2 = 1 + c*5
        cnt = 0
        for i in range(4):
            if lst[r2+i][c2] == "*":
                cnt += 1
        cnt_l[cnt] += 1

print(*cnt_l)