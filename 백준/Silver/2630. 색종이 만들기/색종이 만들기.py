def dfs(r, c, n):
    cnt = 0
    for i in range(r,r+n):
        for j in range(c,c+n):
            cnt += board[i][j]
    if cnt == n*n or cnt == 0:
        return [1,0] if cnt == 0 else [0,1]
    l1 = dfs(r, c, n//2)
    l2 = dfs(r, c+n // 2, n // 2)
    l3 = dfs(r+n // 2, c, n // 2)
    l4 = dfs(r+n // 2, c+n // 2, n // 2)

    return [l1[0]+l2[0]+l3[0]+l4[0], l1[1]+l2[1]+l3[1]+l4[1]]


n = int(input())

board = [list(map(int, input().split())) for _ in range(n)]

black, white = dfs(0,0,n)
print(black)
print(white)