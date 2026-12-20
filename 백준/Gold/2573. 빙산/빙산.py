from collections import deque


def melts(lst):
    temp = [[0]*m for i in range(n)]
    for r in range(n):
        for c in range(m):
            if lst[r][c] ==0: continue
            cnt = 0
            for dr,dc in drc:
                t_r,t_c = r+dr, c+dc
                if t_r < 0 or t_c < 0 or t_r > n-1 or t_c > m-1:continue
                if lst[t_r][t_c] == 0:
                    cnt += 1
            temp[r][c] =  lst[r][c] - cnt if lst[r][c] - cnt > 0 else 0
    return temp
def check(lst):
    for r in range(n):
        for c in range(m):
            if lst[r][c] > 0: return True
    return False
def bfs(s_pos, visit):
    que = deque()
    que.append(s_pos) #시작위치
    visit[s_pos] = True
    while que:
        cur_r, cur_c = que.popleft()
        for dr, dc in drc:
            t_r,t_c = cur_r + dr, cur_c + dc
            if t_r < 0 or t_c < 0 or t_r > n-1 or t_c > m-1:
                continue
            elif (t_r,t_c) in visit:
                continue
            elif lst[t_r][t_c] == 0:
                continue
            que.append((t_r,t_c))
            visit[(t_r,t_c)] = True
    return
def is_split(lst):
    cnt = 0
    visit = {}
    for r in range(n):
        for c in range(m):
            if lst[r][c] != 0 and (r,c) not in visit:
                bfs((r,c),visit)
                cnt += 1
    if cnt == 1:
        return False
    else:
        return True





n, m = map(int, input().split())
lst = [list(map(int,input().split())) for i in range(n)]
drc = [(-1,0), (1,0), (0,-1), (0,1)]

flag = True
years = 0
while flag:
    lst = melts(lst)
    # print()
    # print(*lst,sep="\n")
    if not check(lst):
        flag = False
    years += 1
    if is_split(lst):
        break
if flag == False :
    print(0)
else:
    print(years)
