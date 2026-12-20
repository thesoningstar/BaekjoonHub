n = int(input())

lst  = []
for i in range(n):
    lst.append(int(input()))
total = 0

for i in range(n-1):
    total += max(lst[i],lst[i+1])
print(total )