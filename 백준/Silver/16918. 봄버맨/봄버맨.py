r, c, n = map(int, input().split())

board = [list(input()) for i in range(r)]

drc = [(1,0), (-1,0), (0,1),(0, -1)]
for i in range(r):
    for j in range(c):
        if board[i][j] == "O":
            board[i][j] = 1
        else:
            board[i][j] = -1

for time in range(n):
    if time == 0:continue
    
    for i in range(r):
        for j in range(c):
            board[i][j] += 1

    for i in range(r):
        for j in range(c):
            if board[i][j] == 3:
                board[i][j] = -1
                for dr, dc in drc:
                    cur_r = i+dr
                    cur_c = j+dc
                    if cur_r < 0 or cur_r >= r or cur_c < 0 or cur_c >= c:
                        continue
                    if board[cur_r][cur_c] != 3:
                        board[cur_r][cur_c] = -1

for i in range(r):
    for j in range(c):
        if board[i][j] != -1:
            print("O",end = "")
        else:
            print(".",end = "")
    print()




