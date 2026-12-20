from collections import deque


def find_out_line(r,c,c_r,c_c,t):
    
    que.append([c_r,c_c])
    check[c_r][c_c] = True
    while que:
        cur = que.popleft()
        cur_r, cur_c = cur[0],cur[1]
        for i in range(4):
            temp_r = cur_r + r_l[i]
            temp_c = cur_c + c_l[i]
            if temp_c  < 0 or temp_c >c -1 or temp_r < 0 or temp_r > r-1 :
                continue
            if check[temp_r][temp_c]:
                continue
            if l[temp_r][temp_c] == 1:
                chesse_que.append([temp_r,temp_c] + [t+1])
                check[temp_r][temp_c] = True
                continue
            que.append([temp_r,temp_c])
            check[temp_r][temp_c] = True

r_l = [-1, 0, 1, 0]
c_l = [0, 1, 0, -1]
r,c = map(int,(input().split()))

l = [list(map(int,input().split())) for i in range(r)]
check = [[False]*c for i in range(r)]
que = deque()
chesse_que = deque()
find_out_line(r,c,0,0,0)
time_cnt = [0]*104*104
cur_time = 0
while chesse_que:
    cur = chesse_que.popleft()
    cur_r,cur_c,cur_time = cur[0],cur[1],cur[-1]
    time_cnt[cur_time ]+=1

    for i in range(4):
        t_r = cur_r + r_l[i]
        t_c = cur_c + c_l[i]
        if t_r < 0 or t_r> r-1 or t_c < 0 or t_c > c-1:
            continue
        if check[t_r][t_c]:
            continue
        if l[t_r][t_c] == 0:
            check[t_r][t_c] = True
            find_out_line(r,c,t_r,t_c,cur_time)
            continue
        chesse_que.append([t_r,t_c]+[cur_time+1])
        check[t_r][t_c] = True

print(cur_time)
print(time_cnt[cur_time])
