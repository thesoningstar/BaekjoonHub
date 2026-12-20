def is_prime(num):
    if num == 1 :
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    return True


n = int(input())

l = [1,2]

num = 3
while len(l) != n:
    if is_prime(num):
        l.append(num)
    num += 1
print(n)
print(*l)