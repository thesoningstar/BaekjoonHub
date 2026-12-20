n  = int(input())
x,y = map(int,input().split())


if n == 1:
    print(0)
elif n == 2:
    print(2)
else:
    vertex = [[1,n],[1,1],[n,1],[n,n]]
    if [x,y] in vertex:
        print(2)
    elif x == 1 or x == n or y == 1 or y == n:
        print(3)
    else:
        print(4)