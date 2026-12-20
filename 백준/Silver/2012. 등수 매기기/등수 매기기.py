n = int(input())
l = [] 

for i in range(n):
    temp = int(input())
    l.append(temp) 

l.sort()
cnt = 0 
for i in range(n):
    if i+1 !=l[i]:
        cnt += abs(i+1 - l[i])
print(cnt)