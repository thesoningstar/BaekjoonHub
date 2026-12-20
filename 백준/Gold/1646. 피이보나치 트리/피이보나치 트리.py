def recur_fibo(level,cnt):
    if cnt == 1:
        return ""
    cnt -= 1
    if cnt <= dp[level-2]:
        return "L"+recur_fibo(level-2,cnt)
    else:
        return "R"+recur_fibo(level-1,cnt-dp[level-2])

n,s,e = map(int,input().split())

if e == s : exit()

dp = [1,1,3]
for i in range(50): dp.append(dp[-1]+dp[-2]+1)

s_step = recur_fibo(n,s)
e_step = recur_fibo(n,e)

same_cnt = -1
for i in range(min(len(s_step),len(e_step))):
    if s_step[i] != e_step[i] :
        same_cnt = i
        break
if same_cnt == -1:
    same_cnt = min(len(s_step),len(e_step))

result = "U"*(len(s_step)-same_cnt)+e_step[same_cnt:]

print(result)