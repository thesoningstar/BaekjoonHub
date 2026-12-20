n = int(input())

for i in range(n):
    k = int(input())
    s = 0
    for i in range(k+1):
        if i*i+i > k:
            break
        s = i
    print(s)
