n = int(input())
chemical = list(map(int,input().split()))

chemical.sort()

small = chemical[:3]
for i in range(0,n-2):
  l = i+1
  r = n-1
  while l <r :
    temp = [chemical[i] ,chemical[r] ,chemical[l]]
    if abs(sum(small)) > abs(sum(temp)):
      small= temp

    if sum(temp) >= 0:
      r -=1
    else:
      l +=1

small.sort()
for i in small:
  print(i,end = " ")
