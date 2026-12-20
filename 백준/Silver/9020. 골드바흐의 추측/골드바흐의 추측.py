def Glod_num(target):
    a = target//2
    b = target//2
    for i in range(1,target//2):
        if prime_num_check[a] == 1 and prime_num_check[b] == 1:
            return a,b
        a -= 1
        b += 1

prime_num_check = [0,0]+[1]*123459
prime_num = []
n = 2
while n < 123457:
    if prime_num_check[n] == 1:
        # prime_num.append(n)
        for i in range(n+n,123457,n):
            prime_num_check[i] = 0
    n+=1
prefix_prime = [0]

t= int(input())

for _ in range(t):
    k = int(input())
    temp = Glod_num(k)
    print(temp[0],temp[1])
