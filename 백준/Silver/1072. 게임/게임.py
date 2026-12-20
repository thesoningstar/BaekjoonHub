x , y = map(int,input().split())


z = (y *100) //x

if z >=99:
  print(-1)
else:
  low = 1
  high = 1000000000
  while low <= high:
      mid = (low + high)//2
      tx = x+ mid
      ty = y + mid
      if 100*ty//tx > z:
        high = mid-1
      else:
        low = mid + 1

  print(high+1)