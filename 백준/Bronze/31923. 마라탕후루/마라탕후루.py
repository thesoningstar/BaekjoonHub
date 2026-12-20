n, p, q = map(int, input().split())

a_l = list(map(int,input().split()))
b_l = list(map(int,input().split()))

flag = False

cnt_l = []
for i in range(n):
    for j in range(200):
        if a_l[i] == b_l[i]:
            break
        a_l[i] += p
        b_l[i] += q

    if a_l[i] == b_l[i]:
        cnt_l.append(j)
    else:
        flag = True

if flag:
    print("NO")
else:
    print("YES")
    print(*cnt_l)


