def prime_num(n):
    if n == 1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True


n = int(input())
n2 = int(input())

prime_list = []

for i in range(n,n2+1):

    if prime_num(i):
        prime_list.append(i)

if prime_list == []:
    print(-1)
else :
    print(sum(prime_list))
    print(min(prime_list))