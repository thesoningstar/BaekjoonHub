a , b = input().split()

s = 0
for i in a:
    s += int(i)
result = 0

for i in b:
    result += s *int(i)

print(result)
