n = int(input())

l = list(map(int,input().split()))
l.sort(reverse=True)

max_k = 0

for i in range(n):
    if l[i] == 0:
        continue
    max_k = max(i+l[i]-1,max_k)
if n == l.count(0):
    print(0)
elif max_k >= n-1:
    print(n)
else:
    print(max_k+1)