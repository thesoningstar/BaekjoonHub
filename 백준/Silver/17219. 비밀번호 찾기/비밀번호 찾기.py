n,m = map(int, input().split())

d = {}
for i in range(n):
    ad, pw = input().split()
    d[ad] = pw
    
for i in range(m):
    ad = input()
    print(d[ad])