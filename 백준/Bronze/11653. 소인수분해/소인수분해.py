n = int(input())

divisor = []


k = 2

while n !=1:
    if n % k == 0:
        n//=k
        divisor.append(k)
        k = 1
    k+=1

for i in divisor:
    print(i)