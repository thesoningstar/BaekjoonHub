n, m = map(int,(input().split()))

d_name = {}
d_idx = {}
for i in range(n):
    t = input()
    d_name[i+1] = t
    d_idx[t] = i+1

for i in range(m):
    t = input()
    if ord('0') <= ord(t[0]) <= ord('9'):
        print(d_name[int(t)])
    else:
        print(d_idx[t])
