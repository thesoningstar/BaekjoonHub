n, a, b = map(int,input().split())

b_l = list(map(int,input().split()))
a_l = list(map(int,input().split()))

b_l.sort()
res = 0

if n % 2 == 1:
    res += b_l[-1]
    b_l.pop()

while len(b_l) > 1:
    temp = b_l[-1] + b_l[-2]
    a_l.append(temp)
    b_l.pop()
    b_l.pop()

a_l.sort()

for i in range(n//2):
    res += a_l[-i-1]
print(res)