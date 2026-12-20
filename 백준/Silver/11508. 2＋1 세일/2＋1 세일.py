n = int(input())
lst = [int(input()) for i in range(n)]
lst.sort(reverse = True)
total = 0
for i in range(0,n,3):
    total += lst[i]
    if i+1 < n:
        total += lst[i+1]
print(total)