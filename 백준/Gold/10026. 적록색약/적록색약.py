from collections import deque
import copy
def check_exception(t_r,t_c):
    global n
    if t_r < 0 or t_c < 0 or t_c > n-1 or t_r > n-1:
        return False
    elif check[t_r][t_c]:
        return False
    else:
        return True


def find_block(temp_l,r,c,k):
    que = deque()
    que.append([r,c])
    check[r][c] = True
    while que:

        temp = que.popleft()
        cur_r, cur_c = temp[0], temp[1]
        for i in range(4):
            t_r = cur_r + r_l[i]
            t_c = cur_c + c_l[i]
            if not check_exception(t_r,t_c) :
                continue
            if temp_l[t_r][t_c] == k:
                check[t_r][t_c] = True
                que.append([t_r,t_c])



r_l = [-1,0,1,0]
c_l = [0,1,0,-1]

n = int(input())

l = [list(input()) for i in range(n)]

normal_l = copy.deepcopy(l)
patient_l = copy.deepcopy(l)

for r in range(n):
    for c in range(n):
        if patient_l[r][c] == "G":
            patient_l[r][c] = "R"


check = [[False]*n for i in range(n)]
cnt1 = 0
for r in range(n):
    for c in range(n):
        if not check[r][c]:
            find_block(normal_l,r,c,normal_l[r][c])
            cnt1+=1

check = [[False]*n for i in range(n)]
cnt2 = 0
for r in range(n):
    for c in range(n):
        if not check[r][c]:
            find_block(patient_l,r,c,patient_l[r][c])
            cnt2+=1


print(cnt1,cnt2)
