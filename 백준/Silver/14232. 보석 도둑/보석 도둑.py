prime_check = [True]*100001

#기저사례
prime_check[0] = prime_check[1] = False

for i in range(2,100001):
    if prime_check[i]:
        for j in range(i+i ,100001,i):
            prime_check[j] = False

prime = []
for i in range(2,100001):
    if prime_check[i]:
        prime.append(i)

n = int(input())
l = []



while n != 1:
    flag = False
    for i in prime:
        if n % i == 0:
            flag = True
            n //= i
            l.append(i)
            break
    if flag == False:
        l.append(n)
        break

print(len(l))
print(*l)