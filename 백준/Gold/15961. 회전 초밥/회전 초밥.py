def Two_Pointer():
  global d ,k ,n ,c
  cnt = 0
  big = 0
  for i in range(k):
    if check[sushi[i]] == 0:
      check[sushi[i]] = 1
      cnt+=1
    else:
      check[sushi[i]]+=1

  if check[c] ==0:
    big = cnt+1
  else:
    big = cnt

  for i in range(1,n):
    check[sushi[i-1]]-=1
    if check[sushi[i-1]] == 0:
      cnt -=1
    check[sushi[(i+k-1)%n]]+=1
    if check[sushi[(i+k-1)%n]]==1:
      cnt +=1

    if check[c] == 0:
      big = max(big,cnt+1)
    else:
      big = max(big,cnt)

  print(big)
  


n,d,k,c = map(int,input().split())
sushi = []
for i in range(n):
  sushi.append(int(input()))
check =[0]*(d+1)

Two_Pointer()
