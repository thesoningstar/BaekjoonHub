n = int(input())

a = list(map(int,input().split()))
b = list(map(int,input().split()))
l = []
for i in range(n):
    l.append([a[i],b[i]])

l.sort(key = lambda x : x[1])

ans = 0
for day in range(n):
    
    ans += l[day][0]+ l[day][1]*day
print(ans)