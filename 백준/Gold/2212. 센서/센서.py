n = int(input())
k = int(input())



sensor = list(map(int,input().split()))
sensor.sort()
if n == 1:
    print(0)
    exit()

total_lenth = sensor[-1] - sensor[0]
distance_list = []
start = sensor[0]

for i in sensor[1:]:
    temp = abs(i - start)
    distance_list.append(temp)
    start = i

distance_list.sort(reverse=True)


for i in range(k-1):
    if len(distance_list)<=i:
        continue
        
    temp = distance_list[i]
    total_lenth -= temp
    
print(total_lenth)