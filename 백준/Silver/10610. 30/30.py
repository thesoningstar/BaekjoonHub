n = input()

k = 0
flag = False

for i in n:
    k+= int(i)
    if i =="0":
        flag = True

if not flag:
    print(-1)
else:
    if k % 3 == 0:
        l = sorted(n,reverse=True)
        ans = "".join(l)
        print(ans)
    else:
        print(-1)