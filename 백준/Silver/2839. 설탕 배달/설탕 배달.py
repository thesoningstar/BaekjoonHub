#3의 배수인가 ?? 5의 배수인가??
#5의 배수라면 3의 배수인가 ??
#소인수 분해를 하면 어떻까 ???
#제한이 작으니 그냥 해결 가능!

wight = int(input())

dp = [0]*5010
dp[3] =1;
dp[5] =1;
for i in range(6,5001):
  if dp[i-3] != 0:
    dp[i] = dp[i-3]+1
  if dp[i-5] !=0:
    dp[i] = dp[i-5] +1

if dp[wight] == 0:
  print(-1)
else:
  print(dp[wight])
