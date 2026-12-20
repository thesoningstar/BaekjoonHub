from math import ceil

n = int(input())
lst = input()


pre_f = (lst[0] == "1")
tail_f = (lst[-1] == "1")

one_split_f =  lst.split("0")

one_split_l = []
for st in one_split_f:
    if st != '':
        one_split_l.append(st)

min_cnt = 9876543210

for idx, st in enumerate(one_split_l):
    if idx == 0 and pre_f:
        min_cnt = min(min_cnt, len(st) - 1)
    elif idx == len(one_split_l)-1 and idx != 0 and tail_f:
        min_cnt = min(min_cnt, len(st) - 1)
    else:
        min_cnt = min(min_cnt, (len(st)+1)//2 - 1)

cnt = 0

# print(f"min cnt = { min_cnt }")
for idx, st in enumerate(one_split_l):
        
        cnt += ceil(len(st)/(min_cnt*2+1))

print(cnt)


