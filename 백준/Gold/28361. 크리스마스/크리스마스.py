n = int(input())
ans_l = []
ans_l.append(1)
if n %3 == 0:
    start = 1
else:
    start = 2
    ans_l.append(2)

for i in range(start,n,3):
    ans_l.append(i + 2)
    ans_l.append(i + 2 - 1)
    ans_l.append((i + 2 - 1 + 2)%n)
if n%3 == 2:
    ans_l[-1] = n
    ans_l.append(1)

print(n)
print(*ans_l)