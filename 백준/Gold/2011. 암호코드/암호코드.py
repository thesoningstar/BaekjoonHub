n = "0"+input()
dp = [0]*5555
dp[0] = 1
if n[1] == "0": dp[1] = 0
else: dp[1] = 1
for i in range(2,len(n)):
    temp, af_temp = int(n[i]) , int(n[i-1])
    if (temp == 0 and af_temp == 0) or (temp == 0 and af_temp >2):
        break
    elif temp == 0:
        dp[i] = dp[i-2]
    elif af_temp == 1 or (af_temp == 2 and temp < 7):
        dp[i] = dp[i-1] + dp[i-2]
    else:
        dp[i] = dp[i-1]
        
result = dp[len(n)-1]%1000000
print(result)