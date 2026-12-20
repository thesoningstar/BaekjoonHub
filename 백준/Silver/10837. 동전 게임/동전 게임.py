k1 = int(input())
n = int(input())

for _ in range(n):
    a,b = map(int,input().split())
    k = k1
    if a == b:
        print(1)

    elif a < b:
        b -= 1
        k -= b
        if a + k > b:
            print(1)
        else:
            print(0)
    else:
        a -= 1
        k -= a
        if b + k + 1 > a:
            print(1)
        else:
            print(0)


