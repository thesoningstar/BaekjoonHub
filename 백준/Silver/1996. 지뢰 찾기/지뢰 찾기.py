
def find_b(r,c):
    global n
    cnt = 0
    for i in range(3):
        for j in range(3):
            cur_r, cur_c = r-1+i , c-1+j
            if cur_r < 0 or cur_c < 0 or cur_r > n-1 or cur_c > n-1:
                continue
            elif l[cur_r][cur_c] == ".":
                continue
            else:
                cnt += int(l[cur_r][cur_c])

    if cnt >= 10:
        return "M"
    else:
        return cnt

n = int(input())
l = [list(input()) for i in range(n)]

res = [["*"]*n for i in range(n)]

for i in range(n):
    for j in range(n):
        if l[i][j] == ".":
            res[i][j] = find_b(i,j)

for i in range(n):
    print(*res[i],sep = "")



