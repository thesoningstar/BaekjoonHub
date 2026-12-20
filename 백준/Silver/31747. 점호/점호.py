n, k = map(int,input().split())

l = list(map(int,input().split()))


one_cnt = 0
two_cnt = 0

for i in range(k):
    if l[i] == 1:
        one_cnt += 1
    else:
        two_cnt += 1
idx = k-1
time = 0
while one_cnt!=0 or two_cnt !=0:
    # print(one_cnt,two_cnt)
    cnt = 0
    if one_cnt > 0:
        one_cnt -= 1
        cnt += 1
    if two_cnt > 0:
        two_cnt -=1
        cnt += 1
    for i in range(cnt):
        idx+=1
        if idx >= n:
            continue
        if l[idx] == 1:
            one_cnt += 1
        else:
            two_cnt += 1
    time += 1

print(time)


