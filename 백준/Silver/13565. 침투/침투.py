from collections import deque

def except_check(r,c):
    global n,m
    if r < 0 or c < 0 or r > n-1 or c >m-1:
        return False
    elif check[r][c] == True:
        return False
    elif l[r][c] == "1":
        return False
    else:
        return True

r_dict = [-1,0,1,0]
c_dict = [0,1,0,-1]

n , m  = map(int,input().split())

l = [list(input()) for i in range(n)]
check = [[False]*m for i in range(n)]
que = deque()
for i in range(m):
    if l[0][i] == "0":
        que.append([0,i])
        check[0][i] = True

while que:
    p = que.popleft()
    cur_r, cur_c = p[0],p[1]
    for i in range(4):
        t_r = cur_r + r_dict[i]
        t_c = cur_c + c_dict[i]
        if not except_check(t_r,t_c):
            continue
        que.append([t_r,t_c])
        check[t_r][t_c] = True

flag = False

for i in range(m):
    if check[n-1][i]:
        flag = True

if flag:
    print("YES")
else:
    print("NO")


