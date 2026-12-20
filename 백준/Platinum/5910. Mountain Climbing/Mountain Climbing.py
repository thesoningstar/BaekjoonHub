from functools import cmp_to_key

def compare(a, b):
    a_up, a_down = a
    b_up, b_down = b

    a_first = a_up + a_down + b_down
    if a_down < b_up:
        a_first += b_up - a_down
    b_first = b_up + b_down + a_down
    if b_down < a_up:
        b_first += a_up - b_down

    if a_first <= b_first:
        return -1
    elif b_first < a_first:
        return 1


n = int(input())

cow_lst = [list(map(int, input().split())) for _ in range(n)]
cow_lst = sorted(cow_lst, key=cmp_to_key(compare))

time = cow_lst[0][0]

wait = 0
for i in range(1,n):
    wait += cow_lst[i-1][1]
    if wait < cow_lst[i][0]:
        time += cow_lst[i][0] - wait
        wait = 0
    else:
        wait -= cow_lst[i][0]


for up,down in cow_lst:
    time += down
print(time)

# 625399601

