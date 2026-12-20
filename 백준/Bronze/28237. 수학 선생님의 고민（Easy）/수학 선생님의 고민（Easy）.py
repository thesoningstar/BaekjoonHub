n = int(input())
l1 = []
l2 = []
for i in range(1,n+1):
    if n % i == 0:
        a = i
        b = n//i
        l1.append([a,b])

for i in range(1,n+2):
    if (n+2) % i == 0:
        a = i
        b = (n+2)//i
        l2.append([a,b])

for a,c in l1:
    for b,d in l2:
        if a*d - b*c == n+1:
            print(a,-b,c,d)
            exit()

print(-1)
