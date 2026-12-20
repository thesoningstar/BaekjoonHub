n = int(input())

a, b = map(int, input().split())
c = int(input())
d_l = [int(input()) for i in range(n)]
d_l.sort(reverse=True)
money = a
kcal = c

for i in range(n):
    if kcal/money < (kcal+d_l[i])/(money+b):
        kcal += d_l[i]
        money += b

print(int(kcal/money))