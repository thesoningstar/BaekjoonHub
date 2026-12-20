n = int(input())

lst = [list(map(int, input().split())) for i in range(n)]

up_lst = []
down_lst = []

for cost, reward in lst:
    if cost <= reward:
        up_lst.append([cost,reward])
    else:
        down_lst.append([cost,reward])

up_lst.sort()
down_lst.sort(key = lambda x : -x[1])

fun_point = 0
flag = False
for cost, reward in up_lst+down_lst:
    if fun_point < cost:
        flag = True
    fun_point += reward - cost


if flag:
    print(0)
else:
    print(1)