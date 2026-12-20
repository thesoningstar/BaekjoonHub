n = int(input())
lst = list(map(int, input().split()))

big_l = [0]
s = lst[0]

for i in range(n-1):
    if lst[i] < lst[i+1]:
        big_l.append(lst[i+1]-s)
    else:
        s = lst[i+1]
res = max(big_l)

print(res)
