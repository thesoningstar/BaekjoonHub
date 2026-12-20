n = int(input())

a = n // 3
b = 0
if n%3 == 1:
    b = 2
    a -= 1
elif n%3 == 2:
    b = 1
else:
    b = 0

res = (3**a * 2**b)%10007

if n == 0:
    print(0)
elif n == 1:
    print(1)
else:
    print(res)