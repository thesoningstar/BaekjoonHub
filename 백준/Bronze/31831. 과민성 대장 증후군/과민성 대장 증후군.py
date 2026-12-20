n, m = map(int, input().split())
stress_lst = list(map(int, input().split()))

stress = 0
pain_day = 0
for day in stress_lst:
    if day > 0:
        stress += day
    else:
        stress += day
        if stress < 0:
            stress = 0

    if stress >= m:
        pain_day += 1

print(pain_day)
