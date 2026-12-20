

n, q = map(int, input().split())
s = input()
s_or_split = s.split("|")
q = list(map(int,input().split()))
d = {}
num_lst = []
num_lst2 = []
for data in s_or_split:
    num_data = list(map(int,data.split("&")))
    num_lst.append(num_data)
    for i in num_data:
        num_lst2.append(i)

cnt = 0
and_lst = []
for idx, data in enumerate(num_lst):
    zero_cnt = 0
    for i in data:
        if i == 0:
            zero_cnt += 1
        d[cnt] = idx
        cnt += 1
    and_lst.append(zero_cnt)

or_cnt = 0
for i in and_lst:
    if i == 0:
        or_cnt += 1

# print(and_lst)
# print(or_cnt)
res = []

for qurey in q:
    idx = qurey-1
    d_idx = d[idx]
    if num_lst2[idx] == 0:
        num_lst2[idx] = 1
        and_lst[d_idx] -= 1
        if and_lst[d_idx] == 0:
            or_cnt += 1
    else:
        num_lst2[idx] = 0
        and_lst[d_idx] += 1
        if and_lst[d_idx] == 1:
            or_cnt -= 1
    if or_cnt == 0:
        res.append(0)
    else:
        res.append(1)

print(*res, sep="")