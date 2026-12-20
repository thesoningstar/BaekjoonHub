#

def Find_sqe(n):
  k = 0
  cnt = 0
  while n > k:
    cnt+=1
    k+= cnt
  # k가 기준 !!! 
  # n-k
  if cnt % 2 == 0:
    print(cnt-(k-n),end = "/")
    print((k-n)+1) 
  else:
    print((k-n)+1,end = "/")
    print(cnt-(k-n) )

n = int(input())
Find_sqe(n)

