def sol():
    n = int(input())
    l = list(map(int, input().split()))
    dp = [[0]*501 for i in range(501)]
    prefix = [0]
    for i in range(n):
        prefix.append(prefix[-1] + l[i])

    #dp[i][j] : i 번째 부터 j 번째 까지의 최소값
    for d in range(1,n):
        for start in range(n-d+1):
            end = start + d
            temp = 9876543210

            for mid in range(start, end):
                temp = min(temp, dp[start][mid] + dp[mid+1][end] + prefix[end] - prefix[start-1])
            dp[start][end] = temp
            
    print(dp[1][n])


t = int(input())

for i in range(t):
    sol()