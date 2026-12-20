n, m, k = map(int,input().split())

l = [list(input()) for i in range(n)]

dp = [[0]*(m) for i in range(n)]

dp[n-1][m-1] = 2

l_r = [0, 1] + list(range(1,k+1))
l_c = [1, 0] + list(range(1,k+1))

for c in range(m-1, -1, -1):
    for r in range(n-1, -1, -1):
        if l[r][c] == "#":
            continue
        state = False
        cnt = 0
        for t in range(len(l_r)):
            t_r = r + l_r[t]
            t_c = c + l_c[t]
            if t_r > n-1 or t_c > m-1:
                continue
            elif l[t_r][t_c] == "#":
                continue
            if dp[t_r][t_c] == 2:
                state = True
            cnt += 1
        if cnt == 0:
            continue
        if state:
            dp[r][c] = 1
        else:
            dp[r][c] = 2


q = int(input())
for _ in range(q):
    a,b = map(int,input().split())
    a-=1
    b-=1
    if dp[a][b] == 1:
        print("First")
    elif dp[a][b] == 2:
        print("Second")



