n = int(input())


coordinate = []

for _ in range(n):
  a,b = map(int,input().split())
  coordinate.append([b,a])
coordinate.sort()

for i in coordinate:
  print(i[1],i[0])