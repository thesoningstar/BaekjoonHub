def func1(x):
    return [x[1],-x[0]]

n,m = map(int,input().split())

lst = [list(map(int, input().split())) for i in range(n)]

lst_sorted = sorted(lst, key= func1)

total_g = 0
total_pay = 0
ans_lst = []
for i in range(n):
    g, pay = lst_sorted[i]
    total_g += g
    if i!=0 and lst_sorted[i-1][1] != pay:
        total_pay = pay
    else:
        total_pay += pay
    if total_g >= m:
        ans_lst.append(total_pay)
        
res =  -1 if len(ans_lst) == 0 else min(ans_lst)

print(res)
