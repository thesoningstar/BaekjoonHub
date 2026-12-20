n,m = map(int, input().split())

board = []
for i in range(n):
    temp = list(input())
    board.append(temp)

for r in range(n):
    for i in range(m//2):
        l_col = i
        r_col = m-1-i
        if board[r][l_col] != ".":
            board[r][r_col] = board[r][l_col]
        elif board[r][r_col] != ".":
            board[r][l_col] = board[r][r_col]

for r in range(n):
    print(*board[r],sep = "")