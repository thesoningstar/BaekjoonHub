n = int(input())

arr= []
w = 0
for i in range(n):
    arr.append(list(map(int,input().split())))
    w += arr[i][0]

for i in range(n):
    arr[i].append(w-arr[i][1]-arr[i][0])

arr.sort(key= lambda x : x[2])

danger = []
for i in arr:
    temp = w - i[0] - i[1]
    w = w-i[0]
    danger.append(temp)

answer = max(danger)

print(answer)