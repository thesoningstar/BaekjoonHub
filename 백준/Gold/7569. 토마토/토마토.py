from collections import deque

def bfs():
    ##초기값 세팅, 익지 않은 토마토 카운팅, 익은 토마토 확산 초기값 설정
    que = deque()
    visit = {}
    drcz = [(0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1)]

    cnt = 0
    for z in range(h):
        for r in range(n):
            for c in range(m):
                if lst[z][r][c] == 0:
                    cnt += 1
                elif lst[z][r][c] == 1:
                    que.append([z,r,c,0])
                    visit[(z,r,c)] = True
    ans = 0
    while que:
        z,r,c,day = que.popleft()
        ans = day
        for dz,dr,dc in drcz:
            t_z = z + dz
            t_r = r + dr
            t_c = c + dc
            if t_z < 0 or t_r < 0 or t_c < 0 or t_z > h-1 or t_r > n-1 or t_c > m-1:
                continue
            elif (t_z,t_r,t_c) in visit:
                continue
            elif lst[t_z][t_r][t_c] in [1,-1]:
                continue
            else:
                que.append([t_z,t_r,t_c,day+1])
                visit[(t_z, t_r, t_c)] = True
                cnt -= 1

    if cnt == 0:
        return day
    else:
        return -1


m,n,h = map(int, input().split())
#c,r,z
lst = []

for z in range(h):
    l = []
    for r in range(n):
        l.append(list(map(int,input().split())))
    lst.append(l)

res = bfs()

print(res)

