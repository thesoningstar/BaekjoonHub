n = int(input())
lst = list(map(int, input().split()))

odd_cnt = 0

for i in range(len(lst)):
    if lst[i] % 2 == 1:
        odd_cnt += 1

even_cnt = n - odd_cnt
check = odd_cnt - even_cnt
# print(check)

if check == 0 or check ==1:
    print(1)
else:
    print(0)