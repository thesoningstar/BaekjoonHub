o_score = list(map(int, input().split()))
j_score = list(map(int, input().split()))

o_total = 0
j_total = 0

flag = False
for i in range(9):
    o_total += o_score[i]
    if o_total > j_total:
        flag = True
    j_total += j_score[i]

if flag :
    print("Yes")
else:
    print("No")
