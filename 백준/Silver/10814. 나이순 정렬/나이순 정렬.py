

n = int(input())

age_name = []
for i in range(n):
    temp = list(input().split())
    temp[0] = int(temp[0])
    age_name.append(temp)

k = sorted(age_name,key = lambda x : x[0])

for i in k:
    print(i[0],i[1])


