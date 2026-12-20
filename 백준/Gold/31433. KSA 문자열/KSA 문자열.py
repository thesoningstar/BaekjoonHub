s = input()
s1= "K"+s
s2 = "KS" + s

s_l =  [s,s1,s2]
cnt = 0
r = "KSA"
ans = []

for k in range(3):
    cnt = 0
    idx = 0

    for i in range(len(s_l[k])):
        if s_l[k][i] == r[idx%3]:
            idx += 1
        else:
            cnt += 1
    cnt += abs(len(s) - idx)
    ans.append(cnt)

ans[1] += 1
ans[2] += 2

res = min(ans)
print(res)