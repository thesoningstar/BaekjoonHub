n,m = map(int,input().split())
s = input()

ascii_cnt = [0]*26

for c in s:
    idx = ord(c) - 97
    ascii_cnt[idx] += 1

for i in range(26):
    for j in range(ascii_cnt[i]):
        ascii_cnt[i] -= 1
        m -= 1
        if m == 0:break
    if m == 0: break

res_s = []
s = s[::-1]
for c in s:
    idx = ord(c)-97
    if ascii_cnt[idx]:
        res_s.append(c)
        ascii_cnt[idx] -= 1
res_s.reverse()
print("".join(res_s))