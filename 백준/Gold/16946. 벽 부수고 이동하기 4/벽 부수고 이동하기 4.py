from collections import deque


def bfs(r, c, num):
    que = deque()
    cnt = 0
    que.append([r,c])
    visit[(r,c)] = True
    lst[r][c] = num

    while que:
        cur_r, cur_c = que.popleft()
        cnt += 1
        for dr, dc in drc:
            t_r, t_c = cur_r + dr, cur_c + dc
            if t_r < 0 or t_c < 0 or t_r > n-1 or t_c > m-1:
                continue
            elif (t_r, t_c) in visit:
                continue
            elif lst[t_r][t_c] == 1:
                continue
            que.append([t_r,t_c])
            visit[(t_r,t_c)] = True
            lst[t_r][t_c] = num
    return cnt


n, m = map(int, input().split())


lst = [list(map(int, input())) for i in range(n)]
visit = {}
d = {}
d[1] = 0
drc = [(0,1),(0,-1),(1,0),(-1,0)]

num = 2
for r in range(n):
    for c in range(m):
        if (r,c) not in visit and lst[r][c] == 0:
            cnt = bfs(r,c,num)
            d[num] = cnt
            num += 1
ans_lst = [[0]*m for i in range(n)]

for r in range(n):
    for c in range(m):
        check = []
        total = 0
        if lst[r][c] != 1:
            continue

        for d_r,d_c in drc:
            t_r, t_c = r + d_r, c + d_c
            if t_r < 0 or t_c < 0 or t_r > n-1 or t_c > m -1:
                continue
            elif (t_r, t_c) not in visit:

                continue
            elif lst[t_r][t_c] in check:
                continue
            check.append(lst[t_r][t_c])
            total += d[lst[t_r][t_c]]
        ans_lst[r][c] = (total + 1)%10

for row in ans_lst:
    print(*row,sep = "")








