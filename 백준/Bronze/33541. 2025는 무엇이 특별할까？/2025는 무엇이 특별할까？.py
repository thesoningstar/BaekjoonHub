x = int(input())

repeat_cnt = 9999 - x

res = -1
for i in range(1, repeat_cnt+1):
    check_x = x + i

    bf_x = ((check_x % 100) + (check_x //100)) ** 2
    if check_x == bf_x:
        res = check_x
        break

print(res)