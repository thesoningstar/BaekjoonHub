s, n = map(int,input().split())
e = list(map(int,input().split()))

k, l = map(int,input().split())

#1번은 점프, 최대한 k 만큼 이동.
# 만약 상대방 개구리 보다 점프가 적다면 최대한 이동

distance_l = []

for i in range(n):
    flog1 = e[i]
    d = abs(s - flog1)
    d -= 2*k
    # print(d)
    if d > 0:
        d = abs(d) * l
    else:
        d = abs(d)
    distance_l.append([d,i+1])

distance_l.sort()
res = distance_l[0]
print(*res)



