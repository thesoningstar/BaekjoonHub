N , k = map(int,input().split())
rank = []
for i in range(N):
    a,b,c,d = map(int,input().split())
    rank.append([b,c,d,a])
rank.sort(reverse = True)

cnt = 0
temp = []
for i in rank:
    if i[3] == k:
        temp = i
        break
    cnt += 1
t = 0
# print(rank)
for i in range(cnt):
    if rank[i][:3] == temp[:3]:
        t+=1
print(cnt+1-t)

