n, x = map(int, input().split())
mirror_l = list(map(int, input().split()))


if n % 2 == 0:
    for i in range(n//2):
        x = mirror_l[i]*2 - x
        x = mirror_l[-1-i]*2 - x
else:
    x = mirror_l[-1]*2-x
    for i in range(n//2):
        x = mirror_l[i]*2 - x
        x = mirror_l[-2-i]*2 - x
print(x)