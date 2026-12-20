d = {}

d["STRAWBERRY"] = 0
d["BANANA"] = 0
d["LIME"] = 0
d["PLUM"] = 0

n = int(input())
for _ in range(n):
    name, cnt = input().split()
    cnt = int(cnt)
    d[name] += cnt

flag = False

for v in d.values():
    if v == 5:
        flag = True
if flag:
    print("YES")
else:
    print("NO")