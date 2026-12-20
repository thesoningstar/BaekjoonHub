def check_range(r,c):
    if r < 0 or c < 0 or r > n-1 or c > n -1:
        return False
    else:
        return True

n = int(input())
l = [list(input()) for i in range(n)]

heart_idx = []
for i in range(1,n-1):
    for j in range(1,n-1):
        if l[i][j] == l[i-1][j] == l[i][j-1] == l[i+1][j] == l[i][j+1] == "*":
            heart_idx = [i, j]

waist_end_idx = []
for r in range(n):
    cur_r, cur_c = heart_idx[0]+r, heart_idx[1]
    if l[cur_r][cur_c] == "_":
        break
    waist_end_idx = [cur_r, cur_c]

right_arm = 0
left_arm = 0

for c in range(1,n):
    cur_r,cur_c = heart_idx
    cur_c -= c
    if not check_range(cur_r,cur_c):
        break
    if l[cur_r][cur_c] == "_":
        break
    left_arm = c

for c in range(1,n):
    cur_r,cur_c = heart_idx
    cur_c += c
    if not check_range(cur_r,cur_c):
        break
    if l[cur_r][cur_c] == "_":
        break
    right_arm = c

left_leg = 0
right_leg = 0

for r in range(1,n):
    cur_r, cur_c = waist_end_idx[0], waist_end_idx[1]-1
    cur_r += r
    if not check_range(cur_r,cur_c):
        break
    if l[cur_r][cur_c] == "_":
        break
    left_leg = r


for r in range(1,n):
    cur_r, cur_c = waist_end_idx[0], waist_end_idx[1]+1
    cur_r += r
    if not check_range(cur_r,cur_c):
        break
    if l[cur_r][cur_c] == "_":
        break
    right_leg = r


waist = waist_end_idx[0] - heart_idx[0]

print(heart_idx[0] + 1 , heart_idx[1] + 1)

print(left_arm,right_arm,waist,left_leg,right_leg)