def is_prime(nums, a, b):
    num = sum(nums)
    for i in range(2,int(num ** 0.5)+1):
        if num % i == 0:
            return b
    return a

n, a, b = map(int, input().split())

temp_1 = list(map(int, input().split()))
temp_2 = list(map(int,input().split()))
lst = [[]] + [[temp_1[i],temp_2[i]] for i in range(n)]

dp = [0]*(n+1)

dp[1] = is_prime(lst[1],a,b)
if n > 1:
    dp[2] = max(dp[1] + is_prime(lst[2],a,b) , is_prime([lst[1][0],lst[2][0]],a,b) + is_prime([lst[1][1],lst[2][1]],a,b))
    
    for i in range(3,n+1):
        dp[i] = max(dp[i-1] + is_prime(lst[i],a,b) , dp[i-2]  + is_prime([lst[i-1][0],lst[i][0]],a,b) + is_prime([lst[i-1][1],lst[i][1]],a,b))

print(dp[n])
