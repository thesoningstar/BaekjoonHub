n, x = map(int, input().split())
price_lst = list(map(int, input().split()))


ans_lst = []

for i in range(n-1):
    temp = (price_lst[i]+price_lst[i+1])*x
    ans_lst.append(temp)

res = min(ans_lst)
print(res)