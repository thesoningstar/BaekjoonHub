l = [False]*30

for i in range(28):
    k = int(input())
    l[k-1] = True

for i in range(30):
    if not l[i]:
        print(i+1)