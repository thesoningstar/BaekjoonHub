prime_num_check = [0,0]+[1]*300000
prime_num = []
n = 2
while n < 300000:
    if prime_num_check[n] == 1:
        # prime_num.append(n)
        for i in range(n+n,300000,n):
            prime_num_check[i] = 0
    n+=1
prefix_prime = [0]
for i in range(1,300000):
    prefix_prime.append(prefix_prime[i-1]+prime_num_check[i])

while True:
    k = int(input())
    if k == 0:
        break
    print(prefix_prime[2*k]-prefix_prime[k])