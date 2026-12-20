n, h = map(int,input().split())

l = list(map(int,input().split()))

l.sort()

for i in l:
    if h >= i:
        h+=1

print(h)