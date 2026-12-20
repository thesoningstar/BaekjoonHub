n = int(input())

lst = list(map(int, input().split()))

big = max(lst)
big_l = []

for i in range(n):
    if lst[i] == big:
        big_l.append(i)

l_win = n-big_l[-1]-1
r_win = big_l[0]

if l_win < r_win:
    print("B")
elif l_win > r_win:
    print("R")
else:
    print("X")
