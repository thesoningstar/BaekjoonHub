N = int(input())


chemical = list(map(int,input().split()))
chemical.sort()

r = 0
l = N-1

ans = sum(chemical[:2])
while r<l:
  temp = chemical[r] + chemical[l]
  if(abs(temp)<abs(ans)):
    ans = temp
  if temp >= 0:
    l-=1
  else:
    r+=1
print(ans)