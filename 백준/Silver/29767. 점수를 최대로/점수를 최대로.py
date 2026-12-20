n, k = map(int,input().split())
lst= list(map(int, input().split()))

prefix = [lst[0]]
for i in lst[1:]:
    prefix.append(prefix[-1] + i)
    
prefix.sort(reverse=True)

res = sum(prefix[:k])
print(res)