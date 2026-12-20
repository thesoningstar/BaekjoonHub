l, n, k = map(int,input().split())

light_s = list(map(int,input().split()))

distances = []
temp = light_s[0]
for i in light_s[1:]:
    temp = i - temp - 1
    distances.append(temp)
    temp = i

distances.sort(reverse=True)
start_p = light_s[0]
last_p =  l - light_s[-1] 
ans = [0]*n
num = 1
while len(ans) < k:
    for i in range(len(distances)):
        if distances[i] <= 0:
            break
        if distances[i] >= 2:
            ans.append(num)
            ans.append(num)
            distances[i] -= 2
        elif distances[i] == 1:
            ans.append(num)
            distances[i] -= 1
    if start_p > 0:
        ans.append(num)
        start_p -= 1
    if last_p > 0:
        ans.append(num)
        last_p -= 1
    num += 1

for i in range(k):
    print(ans[i])