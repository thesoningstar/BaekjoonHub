n = int(input())


check = len(str(n))+1

cnt = 0
while len(str(n)) < check:
    n *= 2
    cnt += 1

res = cnt -1 

print(res)

