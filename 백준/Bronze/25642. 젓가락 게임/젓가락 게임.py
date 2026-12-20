t_cnt, j_cnt = map(int,input().split())

step = 0
while not(t_cnt >= 5 or j_cnt >= 5):
    if step % 2 == 0:
        j_cnt += t_cnt
    else:
        t_cnt += j_cnt
    
    step += 1
if j_cnt >= 5:
    print("yt")
else:
    print("yj")