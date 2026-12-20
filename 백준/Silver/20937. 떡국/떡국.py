n = int(input())
lst = list(map(int, input().split()))

cnt_l = [0]*50001


for i in lst:
    cnt_l[i] += 1

res = max(cnt_l)
print(res)