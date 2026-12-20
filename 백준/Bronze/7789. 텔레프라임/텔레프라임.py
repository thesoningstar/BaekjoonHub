def is_p(num):
    if num == 0 or num == 1:
        return False
    for i in range(2,num):
        if num % i == 0:
            return False

    return True

a,b = input().split()

num = int(b + a)

a = int(a)

if is_p(num) and is_p(a):
    print("Yes")
else:
    print("No")