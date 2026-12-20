n = int(input())

def Make_inclusing(cur_num,n,cnt,idx):
  global total
  if cur_num > n:
     return
  if(cnt>0):
    if cnt%2 == 0:
      total-=n//cur_num
    else:
      total +=n//cur_num
  for i in range(idx,len(real_divisor)):
    Make_inclusing(cur_num*real_divisor[i],n,cnt+1,i+1)

t = 11
divisor = []
total = 0

while t<= n:
  divisor.append(t)
  t = t*10 +1
c=[]

for i in range(0,len(divisor)-1):
  for j in range(i+1,len(divisor)):
    if divisor[j] % divisor[i] == 0:
      divisor[j] = 2

real_divisor = []
for i in divisor:
  if i != 2:
    real_divisor.append(i)


Make_inclusing(1,n,0,0)


print(total)
