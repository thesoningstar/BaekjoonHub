from collections import deque



def bfs():
    global r,c
    r_l = [0,0,1,-1]
    c_l = [1,-1,0,0]
    que = deque()
    start = []
    for i in range(r):
        for j in range(c):
            if l[i][j] == 2:
                start_r,start_c = i,j
                que.append([i,j])
                check[start_r][start_c] = 0
            elif l[i][j] == 0:
                check[i][j] = 0

    while que:
        cur_r,cur_c = que.popleft()

        # print(cur_r,cur_c)
        for i in range(4):
            temp_r, temp_c = cur_r + r_l[i], cur_c + c_l[i]
            if temp_r < 0 or temp_c < 0 or temp_c>=c or temp_r>=r:
                continue
            elif check[temp_r][temp_c] != -1:
                continue
            elif l[temp_r][temp_c] == 0:
                continue
            que.append([temp_r, temp_c])
            check[temp_r][temp_c] = check[cur_r][cur_c]+1

    check[start_r][start_c] = 0
    for i in range(r):
        print(*check[i])





r, c = map(int,input().split())
l = [list(map(int,input().split())) for i in range(r)]
check = [[-1]*c for i in range(r)]

# print(check)
bfs()

