p1_lst = list(map(int,input().split()))
p2_lst = list(map(int,input().split()))

s = sum(p1_lst)
t = sum(p2_lst)

res = 0
if s > t:
    res = s
else:
    res = t
print(res)