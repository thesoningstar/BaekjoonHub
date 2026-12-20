from collections import Counter

n = input()
k = input()

n_cnt = Counter(n)

for i in k:
    n_cnt[i]-=1
sol_len = len(n) - len(k)

t = "9876543210"
result = ""
while sol_len != 0:
    for i in t:
        if n_cnt[i] < 1:
            continue
        cnt = 0
        idx = n.find(i)
        temp_cnt = n_cnt - Counter(n[idx:])
        if temp_cnt == {}:
            n = n[idx+1:]
            sol_len-=1
            result += i
            n_cnt[i] -=1
            break



print(result)









