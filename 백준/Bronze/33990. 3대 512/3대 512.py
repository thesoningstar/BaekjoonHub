t = int(input())

lst = []
for i in range(t):
    a,b,c = map(int, input().split())
    if a+b+c >= 512 :
        lst.append(a+b+c)
if lst:
    res= min(lst)
else:
    res= -1
    
print(res)
 

