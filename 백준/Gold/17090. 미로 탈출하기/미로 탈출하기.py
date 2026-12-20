import sys
sys.setrecursionlimit(550*550)

MoveTo = {"U": [-1, 0], "R": [0, 1], "D": [1, 0], "L": [0, -1], "0": [-9, -9]}



def bfs(y, x):
    locationYX = MoveTo[miro[y][x]]
    if sum(locationYX) == -18:
        return 999
    if c[y + locationYX[0]][x + locationYX[1]]:
        c[y + locationYX[0]][x + locationYX[1]] = False
        dp[y][x] = bfs(y + locationYX[0], x + locationYX[1])
        return dp[y][x]
    else:
        dp[y][x] = dp[y + locationYX[0]][x + locationYX[1]]
        return dp[y][x]

n , m = map(int, input().split())


miro = []
c = [[0] * m for _ in range(n)]

miro.append("0" * (m + 2))
for i in range(n):
    miro.append("0" + input() + "0")
miro.append("0" * (m + 2))

c = [[True] * (m + 2) for _ in range(n + 2)]
dp = [[True] * (m + 2) for _ in range(n + 2)]

cnt = 0
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if c[i][j]:
            c[i][j] = False
            dp[i][j] = bfs(i, j)
        if dp[i][j] == 999:
            cnt+=1

print(cnt)
