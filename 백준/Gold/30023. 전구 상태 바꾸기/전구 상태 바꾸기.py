def change_alpha(l_t, k):
    cnt = 0
    for i in range(len(l_t)-2):
        if l_t[i] != k:
            t =  (3 + k - l_t[i])%3
            l_t[i] = (l_t[i] + t )% 3
            l_t[i+1] = (l_t[i+1] + t) % 3
            l_t[i+2] = (l_t[i+2] + t) % 3
            cnt += t
        else:
            pass

    l_k = [k]*len(l_t)
    if l_t == l_k:
        return cnt
    else:
        return -1

n = int(input())
s = input()

l = []
for i in s:
    if i == "R": l.append(0)
    elif i == "G": l.append(1)
    else: l.append(2)

res = []
for i in range(3):
    l_t = l[:]
    check = change_alpha(l_t,i)
    if check >= 0:
        res.append(check)

if len(res) == 0: print(-1)
else: print(min(res))