from collections import deque

def next_check(temp_r,temp_c):
    global r,c
    if temp_c < 0 or temp_c > c - 1 or temp_r < 0 or temp_r > r - 1:
        return False
    elif check[temp_r][temp_c]:
        return False
    else:
        return True

def find_out_line(r,c):
    que.append([0,0])
    check[0][0] = True
    cnt = 0
    while que:
        cur = que.popleft()
        cur_r, cur_c , = cur[0],cur[1]
        for i in range(4):
            temp_r = cur_r + r_l[i]
            temp_c = cur_c + c_l[i]
            if not next_check(temp_r,temp_c): continue

            if l[temp_r][temp_c] == 2:
                l[temp_r][temp_c] = 0
                check[temp_r][temp_c] = True
                cnt +=1
            elif l[temp_r][temp_c] == 1:
                l[temp_r][temp_c] +=1
            else:
                que.append([temp_r,temp_c])
                check[temp_r][temp_c] = True
    return cnt
r_l = [-1, 0, 1, 0]
c_l = [0, 1, 0, -1]
r,c = map(int,(input().split()))
l = [list(map(int,input().split())) for i in range(r)]
check = [[False]*c for i in range(r)]
que = deque()
time_cnt = [0]*max(r,c)
t = 0
while True:
    t +=1
    time_cnt = find_out_line(r,c)
    check = [[False] * c for i in range(r)]
    for i in range(r):
        for j in range(c):
            if l[i][j] == 2:
                l[i][j] = 1
    if time_cnt == 0:
        break
print(t-1)


