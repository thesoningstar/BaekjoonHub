def check(nums):
    total = 1
    for num in nums:
        total *= num
    return total

n = int(input())

lst = []
while n:
    lst.append(n%10)
    n //= 10
lst.reverse()
flag = False

for i in range(1, len(lst)):
    if check(lst[0:i]) == check(lst[i:]):
        flag = True


if flag:
    print("YES")
else:
    print("NO")