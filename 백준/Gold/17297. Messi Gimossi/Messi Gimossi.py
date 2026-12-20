def dfs(idx, n):
    global ans
    left = dp[idx-1]
    if n == left + 1:
        ans = "Messi Messi Gimossi"
        return
    if idx == 1 or idx == 2:
        if idx == 1:
            ans = messi1[n-1]
        else:
            ans = messi2[n-1]
        return
    if n <= left:
        dfs(idx - 1, n)
    else:
        dfs(idx - 2, n - (dp[idx-1]+1))

n = int(input())
messi1 = "Messi"
messi2 = "Messi Gimossi"
ans = ""
dp = [0, 5, 13]


while dp[-1] <= 2**30:
    dp.append(dp[-1]+dp[-2]+1)

dfs(len(dp)-1, n)
print(ans)
