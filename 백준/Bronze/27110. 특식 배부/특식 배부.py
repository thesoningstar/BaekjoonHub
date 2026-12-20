n = int(input())

l = list(map(int,input().split()))

result = 0

for i in l:
    if i >= n:
        result += n
    else:
        result += i
print(result)
    
