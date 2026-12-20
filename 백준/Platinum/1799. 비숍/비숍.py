def check(r,c):
    global n
    if l[r][c] == 0:
        return True
    if check_diagonal1[r + c]: return True

    if check_diagonal2[n-r + c]:return True
def place_bishop(r,c,state):
    global n
    check_diagonal1[r+c] = state
    check_diagonal2[n-r + c] = state

def white_backtraking(idx,cnt):
    global n,total_cnt
    total_cnt = max(total_cnt,cnt)
    for i in range(idx,len(white_location)):
        t_r,t_c = white_location[i][0], white_location[i][1]
        if check(t_r, t_c):
            continue
        place_bishop(t_r,t_c,True)
        white_backtraking(i+1,cnt+1)
        place_bishop(t_r,t_c,False)
def black_backtraking(idx,cnt):
    global n,total_cnt
    total_cnt = max(total_cnt,cnt)
    for i in range(idx,len(black_location)):
        t_r,t_c = black_location[i][0], black_location[i][1]
        if check(t_r, t_c):
            continue
        place_bishop(t_r,t_c,True)
        black_backtraking(i+1,cnt+1)
        place_bishop(t_r,t_c,False)

check_diagonal1 = [False]*20
check_diagonal2 = [False]*20
white_location = []
black_location = []
n = int(input())
l = [list(map(int,input().split())) for i in range(n)]

for i in range(n):
    for j in range(n):
        if (i+j)%2 == 0: white_location.append([i,j])
        else: black_location.append([i,j])

result = total_cnt = 0
white_backtraking(0,0)
result += total_cnt
total_cnt = 0
black_backtraking(0,0)
result += total_cnt

print(result)