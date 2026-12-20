lst = list(map(int, input().split()))
n = lst.pop()

n *= 4
avg = sum(lst)

need = n - avg

if need <= 0:
    print(0)
else:
    print(need)