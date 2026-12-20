n = int(input())

loca_l = [0]+list(map(int, input().split()))
time_l = [0]+list(map(int, input().split()))

total_time = loca_l[-1]

loca_l.reverse()
time_l.reverse()

for i in range(n):
    if total_time < time_l[i]:
        total_time = time_l[i]
    total_time += loca_l[i] - loca_l[i+1]

print(total_time)