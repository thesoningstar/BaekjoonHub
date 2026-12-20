import sys

input = sys.stdin.readline

def check_pp(num):
    str_num = "0"+str(num)
    for i in range(1,len(str_num)):
        af, bf = (map(int,[str_num[:i], str_num[i:]]))
        if af == 0: af = 1
        check_num = af * bf + 1
        if is_prime[check_num] == False:
            return False
    return True



is_prime = [True]*100010

is_prime[0] = is_prime[1] = False
cnt = 0
for i in range(2,100010):
    if is_prime[i]:
        for j in range(i*2 , 100010, i):
            cnt += 1
            is_prime[j] = False
dp = [0]*100010

for i in range(1,100001):
    if check_pp(i):
        dp[i] = dp[i-1] + 1
    else:
        dp[i] = dp[i-1]

            
t = int(input())

for _ in range(t):
    num = int(input())
    print(dp[num])