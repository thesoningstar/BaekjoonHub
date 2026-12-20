def check_win(x, y, color):
    dxy = [(1,0),(1,1),(0,1),(-1,1)]

    for k in range(4):
        cnt1 = 0
        for i in range(6):
            dx, dy = dxy[k]
            dx, dy = dx*i, dy*i
            tx, ty = x + dx, y + dy
            if tx < 1 or ty < 1 or tx > 19 or ty > 19:
                break
            if board[tx][ty] == color:
                cnt1 += 1
            else:
                break

        for i in range(6):
            dx, dy = dxy[k]
            dx, dy = -dx*i, -dy*i
            tx, ty = x + dx, y + dy
            if tx < 1 or ty < 1 or tx > 19 or ty > 19:
                break
            if board[tx][ty] == color:
                cnt1 += 1
            else:
                break

        if cnt1-1 == 5:
            return True


    return False

n = int(input())

cmd_lst = [list(map(int, input().split())) for _ in range(n)]
board = [[0]*20 for i in range(20)]

result = -1


for i in range(n):
    x, y = cmd_lst[i]
    if i % 2 == 0:
        board[x][y] = 1
    else:
        board[x][y] = 2
    if check_win(x,y,board[x][y]):
        result = i + 1
        break

print(result)