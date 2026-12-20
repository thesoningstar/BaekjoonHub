def dfs(idx, n):
    global ans
    left_len = dp[idx-1]
    mid_len = idx-1 + 3
    right_len = left_len + mid_len + 1

    if left_len < n <= left_len + mid_len:
        if n - left_len == 1:
            ans = "m"
        else:
            ans = "o"
    elif n <= left_len:
        dfs(idx-1, n)
    else:
        dfs(idx-1, n - (left_len + mid_len))

n = int(input())


dp = [0, 3, 10]
k = 2
while dp[-1] < 10**9:
    dp.append(dp[-1]*2 + (k+3))
    k += 1


ans = ""
dfs(len(dp)-1, n)

print(ans)