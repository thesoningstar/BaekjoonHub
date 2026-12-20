def leap_check(x):
    return x%4==0 and x%100!=0 or x%400==0

def month_check(y,m):
    if m == 2:
        if leap_check(y): return 29
        else: return 28
    elif m in [4,6,9,11]:
        return 30
    else:
        return 31


def after_m(y, m):
    m -= 1
    if m == 0:
        y -=1
        m = 12
    d = month_check(y,m)
    print(y,m,d)



t = int(input())

for i in range(t):
    y,m = map(int,input().split())
    after_m(y, m )