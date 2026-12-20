n = int(input())

lst = list(map(int,input().split()))
lst.sort()
d_lst = []
even_lst = []
odd_lst = []

for i in range(n-1):
    d = lst[i+1] - lst[i]
    if d % 2 == 0:
        even_lst.append(d)
    else:
        odd_lst.append(d)
    d_lst.append(d)

for i in range(len(d_lst)-1):
    if (d_lst[i] + d_lst[i+1]) % 2 == 0:
        even_lst.append(d_lst[i] + d_lst[i+1])

res1 = min(even_lst) if even_lst else -1
res2 = min(odd_lst) if odd_lst else -1
print(res1, res2)