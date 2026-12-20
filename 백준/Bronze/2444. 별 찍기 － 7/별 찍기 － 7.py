n = int(input())

for i in range(1,n*2):
  print(" "*abs(n-i),end = "")
  print("*"*((n-abs(n-i))*2 -1))