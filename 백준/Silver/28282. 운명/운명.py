x, k = map(int, input().split())
lst = list(map(int, input().split()))


lst_k = [0]*(k+1)

for i in range(x, x*2):
    res = lst[i]
    lst_k[res] += 1

total = 0
for i in range(x):
    left = lst[i]
    t = sum(lst_k) - lst_k[left] 
    total += t
print(total)