def gcd(a,b):
    while b != 0:
        a,b = b, a%b
    return a
t = int(input())

prefix = [0]*1001
prefix[1] = 3
for i in range(2,1000+1):
    cnt = 0
    for j in range(1,i+1):
        if gcd(i,j) == 1:
            cnt += 1

    prefix[i] = prefix[i-1] + cnt*2

for _ in range(t):
    n = int(input())
    print(prefix[n])

