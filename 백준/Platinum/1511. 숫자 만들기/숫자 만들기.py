num_lst = list(map(int, input().split()))

total = sum(num_lst)

big_cnt = max(num_lst)
big_idx = num_lst.index(big_cnt)

if big_cnt > total - big_cnt+1:
    big_cnt = total - big_cnt+1
    num_lst[big_idx] = big_cnt

total = sum(num_lst)
make_num_lst = []

while total != 0:
    
    find_idx = 0
    max_cnt = max(num_lst)
    
    if max_cnt > total - max_cnt:
        find_idx = num_lst.index(max_cnt)
    else:
        for i in range(9,-1,-1):
            if num_lst[i] == 0:
                continue
            if len(make_num_lst) == 0:
                find_idx = i
                break
            elif make_num_lst[-1] == i:
                continue
            else:
                find_idx = i
                break

    make_num_lst.append(find_idx)
    num_lst[find_idx] -=1
    total = sum(num_lst)


if make_num_lst[0] == 0 and len(make_num_lst) > 1:
    make_num_lst.pop(0)

print(*make_num_lst,sep = "")