import sys 

input = sys.stdin.readline
n,q = map(int, input().split())

t_lst = list(map(int, input().split()))
s_lst = list(map(int, input().split()))

apple_l = [[t_lst[i],s_lst[i],0] for i in range(n)]

t_lst.sort()
apple_l.sort()

big_apple = 0
big_apple_cnt = 0

for i in range(n-1,-1,-1):
    t,s,k = apple_l[i]
    if big_apple < s:
        big_apple = s
        big_apple_cnt = 1
    elif big_apple == s:
        big_apple_cnt +=1

    apple_l[i][2] = big_apple_cnt

# print(*apple_l)
for _ in range(q):
    num = int(input())
    low = 0
    high = n-1
    ans = -1

    while low <= high:
        mid = (low + high) //2
        if t_lst[mid] < num:
            low = mid + 1
        else:
            ans = mid
            high = mid -1
    # print(apple_l[ans])
    if ans == -1:
        print(0)
    else:
        print(apple_l[ans][2])
