def make_repunit(n):
    return int("1"*n)

x, y = map(int,input().split())


res = make_repunit(x) + make_repunit(y)

print(res)