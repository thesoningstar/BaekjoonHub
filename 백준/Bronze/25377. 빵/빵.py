n = int(input())
l = [] 

for i in range(n):
    a, b = map(int,input().split())
    
    if a <= b:
        l.append(b)
        
if len(l) == 0:
    print(-1)
else:
    print(min(l))