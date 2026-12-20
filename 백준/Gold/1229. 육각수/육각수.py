six_sequence = [1,6]

dp = [0]*1000001
dp[1] = 1
dp[6] = 1

temp = 6
n = 2

while True:
    temp = temp + n*4 +1
    if temp > 1000000:
        break
    dp[temp] = 1
    six_sequence.append(temp)
    n += 1


n = int(input())

for i in range(2,n+1):
    small = 987654321
    if dp[i] == 1:
        continue
    for six_num in six_sequence:
        if i - six_num < 1:
            break
        small = min(dp[i - six_num], small)
    dp[i] = small + 1

print(dp[n])