T = int(input())

apart = []
t = []
for j in range(16):
  t.append(j)
apart.append(t)
for i in range(1,16):
    apart.append([0,1])
    for j in range(2,16):
        apart[i].append(apart[i-1][j]+apart[i][j-1])

for _ in range(T):
    k = int(input())
    n = int(input())
    print(apart[k][n])