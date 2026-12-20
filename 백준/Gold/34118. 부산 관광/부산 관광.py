def bf3day(end_day):
    small = p3*2
    start_day = end_day-3 + 1

    if start_day < 0:
        start_day = 0
    small = min(small, a[start_day : end_day+1].count(1) * p1 + p3)
    small = min(small, b[start_day : end_day+1].count(1) * p1 + p3)


    return small

def bf5day(end_day):
    start_day = end_day - 5 + 1
    dp_a = [0] * 12
    dp_b = [0] * 12
    for i in range(5):
        dp_a[i] = dp_a[i - 1] + a[start_day + i] * p1
        dp_b[i] = dp_b[i - 1] + b[start_day + i] * p1

        dp_a[i] = min(dp_a[i - 3] + p3, dp_a[i])
        dp_b[i] = min(dp_b[i - 3] + p3 , dp_b[i])

        dp_a[i] = min(dp_a[i - 5] + p5, dp_a[i])
        dp_b[i] = min(dp_b[i - 5] + p5 , dp_b[i])

    return dp_a[4] + dp_b[4]


n = int(input())

a = [0] + list(map(int, input())) + [0, 0, 0, 0, 0]
b = [0] + list(map(int, input())) + [0, 0, 0, 0, 0]

p1, p3, p5, pp = map(int, input().split())

dp_total = [0] * (n + 10)

for day in range(1,n+1):
    dp_total[day] = dp_total[day-1] + a[day]*p1 + b[day]*p1
    dp_total[day] = min(bf3day(day) + dp_total[day-3],dp_total[day])

    dp_total[day] = min(bf5day(day) + dp_total[day-5],dp_total[day])
    dp_total[day] = min(dp_total[day-4] + pp ,dp_total[day])

# print(dp_total)
print(dp_total[n])


