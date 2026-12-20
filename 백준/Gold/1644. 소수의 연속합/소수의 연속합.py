def Eratos():
    for i in range(2,4000001):
        if prime[i]:
            prime_list.append(i)
        for j in range(i*2,4000001,i):
            prime[j] = False
prime_list = []
prime = [True]*4000001
prime[0] =  prime[1] = False
Eratos()

n = int(input())

right = 1
left = 0
cnt = 0
pointer_sum = prime_list[right] + prime_list[left]
if prime[n]:
    cnt  +=1
while right < len(prime_list)-1 and n != 2 :
    if n == pointer_sum:
        cnt +=1
        right +=1
        pointer_sum += prime_list[right]
    elif n > pointer_sum:
        right += 1
        pointer_sum += prime_list[right]
    elif n < pointer_sum:
        if left +1 == right:
            right += 1
            pointer_sum += prime_list[right]
        else:
            pointer_sum -= prime_list[left]
            left +=1


print(cnt)