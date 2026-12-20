# #가장 기본 소수 판별 함수
# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2,num):
#         if num % i == 0:
#             return False
#     return True
#
def is_prime_fast(num):
    if num <= 0:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

st = input()
total  = 0

for i in st:
    num = ord(i)
    if num >= 97:
        num -= 96
    else:
        num -= 38
    total += num

if is_prime_fast(total):
    print("It is a prime word.")
else:
    print("It is not a prime word.")