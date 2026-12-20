def dfs(r, c):
    global w,h
    if r > h-1 or r < 0 or c > w-1 or c < 0:return
    if board[r][c] == 2: return
    if board[r][c] == 0:return

    board[r][c] = 2 #방문여부 확인
    drc = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    for dr,dc in drc:
        dfs(r+dr, c+dc)



while True:
    w, h = map(int, input().split())
    if h == w == 0:
        break
    board = []
    for i in range(h):
        row = list(map(int, input().split()))
        board.append(row)
    cnt = 0
    for i in range(h):
        for j in range(w):
            if board[i][j] == 1:
                dfs(i,j)
                cnt += 1
    print(cnt)