n,m = map(int, input().split())

lst = list(map(int, input().split()))

negs = [0]
poss = [0]

for i in lst:
    if i > 0:
        poss.append(i)
    else:
        negs.append(-i)

poss.sort()
negs.sort()

total = 0

for i in range(len(poss)-1,-1,-m):
    total += poss[i]*2
for i in range(len(negs)-1,-1,-m):
    total += negs[i]*2
total -= max(poss[-1],negs[-1])
print(total)
    