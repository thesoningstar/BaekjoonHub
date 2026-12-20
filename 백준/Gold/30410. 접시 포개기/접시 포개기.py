n = int(input())

l = list(map(int,input().split()))

one_cnt = 0
two_cnt = 0

cnt_l = []
for i in l:
    if i == 1:
        if two_cnt:
            cnt_l.append([2,two_cnt])
        one_cnt += 1
        two_cnt = 0
    elif i == 2:
        if one_cnt:
            cnt_l.append([1,one_cnt])
        two_cnt += 1
        one_cnt = 0
if two_cnt:
    cnt_l.append([2,two_cnt])
if one_cnt:
    cnt_l.append([1,one_cnt])

new_cnt_l = []

two_cnt = 0
for num,cnt in cnt_l:
    if num == 1:
        if cnt % 2 == 1:
            new_cnt_l.append(two_cnt + cnt//2)
            two_cnt = cnt//2
        elif cnt % 2 == 0:
            two_cnt += cnt//2
    elif num == 2:
        two_cnt += cnt

new_cnt_l.append(two_cnt)
max_value = max(new_cnt_l)*2

high_bit = 0
for i in range(40):
    if max_value & (1<<i):
        high_bit = i

res = 2**high_bit

print(res)