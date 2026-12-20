def add_cnt(cur_, cnt):
    for i in range(len(cur_)):
        cur_[i] += cnt
    return cur_
n = int(input())
l = list(map(int, input().split()))
bit = []

for i in l:
    if i == 0:
        continue
    temp = []
    for k in range(30):
        if i & (1 << k):
            temp.append(k)
    temp.reverse()
    bit.append(temp)

total = 0

# print(bit)
for i in range(1, n):

    af, cur = bit[i - 1], bit[i]
    cnt = 0
    if af[0] < cur[0]:
        continue

    cnt += af[0] - cur[0]
    cur = add_cnt(cur, af[0] - cur[0])
    for j in range(1,len(af)):
        if j == len(cur):
            add_cnt(cur,1)
            cnt += 1
            break
        elif af[j] > cur[j]:
            add_cnt(cur,1)
            cnt += 1
            break
        elif cur[j] > af[j]:
            break
    total += cnt
# print(bit)
print(total)