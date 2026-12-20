from collections import deque

r_dict = [1,0,-1,0]
c_dict = [0,1,0,-1]

def except_check(r,c):
    global n
    if r<0 or r > n-1 or c <0 or c > n-1:
        return False
    elif l[r][c] == 1:
        return False
    elif check[r][c]:
        return False
    else:
        return True

def bfs(total,virus_start):
    que = deque()
    for i in range(n):
        for j in range(n):
            check[i][j] = False

    for i in virus_start:
        que.append(i+[0])
        check[i[0]][i[1]] = True

    if total == 0 :
        return 0
    while que:
        q = que.popleft()
        cur_r,cur_c,cnt = q[0],q[1],q[2]

        for i in range(4):
            t_r = cur_r + r_dict[i]
            t_c = cur_c + c_dict[i]
            if not except_check(t_r,t_c):
                continue
            que.append([t_r,t_c]+[cnt+1])
            check[t_r][t_c] = True
            if l[t_r][t_c] == 0:
                total-=1
                if total == 0:
                    return cnt+1

    return -1


def dfs(idx,virus,m):
    if len(virus) == m:
        ans.append(bfs(total,virus))
        return
    for i in range(idx,len(virus_loca)):
        dfs(i+1,virus +[virus_loca[i]],m)


n , m = map(int,input().split())
check = [[False]*n for _ in range(n)]
l = [list(map(int,input().split())) for _ in range(n)]
virus_loca = []

total = n*n

for i in range(n):
    for j in range(n):
        if l[i][j] == 2:
            virus_loca.append([i,j])
            total -=1
        elif l[i][j] == 1:
            total-=1

ans = []
dfs(0,[],m)

if max(ans) == -1:
    print(-1)
else:
    s = 987654321
    for i in ans:
        if  i == -1 :
            continue
        s = min(s,i)
    print(s)