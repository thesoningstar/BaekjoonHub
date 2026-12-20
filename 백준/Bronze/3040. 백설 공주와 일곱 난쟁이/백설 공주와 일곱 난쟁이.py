l = [] 
for i in range(9):
    k = int(input())
    l.append(k)

### 가짜의 위치를 찾는다!!!! ###
x1 = 0
x2 = 0 
s = sum(l) - 100

for i in range(0,8):
    for j in range(i+1,9):
        if l[i] + l[j] == s:
            x1 , x2 =  i , j
for i in range(9):
    if i == x1 or i == x2:
        continue
    else:
        print(l[i])
    