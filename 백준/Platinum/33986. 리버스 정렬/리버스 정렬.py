def reversed(a, b):
    if a == b:return
    if a>b : a,b = b,a
    ans_l.append([a,b])
    while a<b:
        p_l[a],p_l[b] = p_l[b], p_l[a]
        a += 1
        b -= 1
    # print(p_l)
    return


n = int(input())
p_l = [0] + list(map(int, input().split()))
ans_l = []


cnt = 0
for i in range(1,n+1):
    for j in range(i,n+1):
        if i % 2 == j % 2 and j%2 != p_l[j]%2:
            reversed(i, j)
            cnt += 1
            break
if cnt:
    reversed(1,cnt)


for i in range(1, n+1):
    if p_l[i] != i:
        for j in range(i+1, n+1):
            if i == p_l[j]:
                reversed(i,j)
                break

print(len(ans_l))
for i in ans_l:
    print(*i)


