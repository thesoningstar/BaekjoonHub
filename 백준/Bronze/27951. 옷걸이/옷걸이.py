import sys
input = sys.stdin.readline

n = int(input())
hanger = list(map(int,input().split()))
hanger_cnt = [hanger.count(1),hanger.count(2),hanger.count(3)]

u, d = map(int,input().split())

u -= hanger_cnt[0]
d -= hanger_cnt[1]

if u < 0 :
    u = 0
if d < 0 :
    d = 0

if u + d > hanger_cnt[2]:
    print("NO")
else:
    u_t = u
    d_t = u
    print("YES")
    for i in hanger:
        if i == 1:
            print("U",end="")
        elif i == 2:
            print("D",end="")
        else:
            if u_t > 0:
                u_t -=1
                print("U",end="")
            else:
                print("D",end="")

