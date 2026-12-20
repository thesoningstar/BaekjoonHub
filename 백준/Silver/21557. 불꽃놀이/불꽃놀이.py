n = int(input())

l = list(map(int,input().split()))

r_fire = l[0] -1
l_fire = l[-1] -1

for i in range(n-3):
    if r_fire < l_fire:
        l_fire-=1
    else:
        r_fire-=1


res = max(r_fire, l_fire)
print(res)