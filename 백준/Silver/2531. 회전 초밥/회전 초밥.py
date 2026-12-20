def Two_Pointer():
  global d ,k ,n ,c
  big = 0
  for i in range(len(sushi)):
    new = [0]*(d+3) 
    cnt = 0
    
    for j in range(i,i+k):

      if new[sushi[j%n]] == 0:
          cnt +=1
          new[sushi[j%n]] = 1  
    if new[c] ==0:
      cnt+=1 

    big = max(big,cnt)  


  print(big)

n,d,k,c = map(int,input().split())
sushi = []
for i in range(n):
  sushi.append(int(input()))


Two_Pointer()
