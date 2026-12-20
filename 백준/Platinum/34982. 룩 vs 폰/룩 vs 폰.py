n,m,k = map(int,input().split())


if n >= m:
    print(1)
elif n == 1:
    print(2)
elif n == 2 and k == n+1 and m == k:
    print(4)
elif n == 2:
    print(3)
else:
    print(5)
