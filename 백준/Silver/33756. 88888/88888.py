import sys 
input = sys.stdin.readline
n = int(input())

for _ in range(n):
    t = int(input())
    if t % 8 != 0 :
        print("No")
    else:
        t = t // 8
        flag = False
        # print(t)
        big = t%10
        while t:
            if t%10 >8:
                flag = True
            if big < t%10:
                flag = True
            else:
                big = t%10
            t//=10

        if flag:
            print("No")
        else:
            print("Yes")