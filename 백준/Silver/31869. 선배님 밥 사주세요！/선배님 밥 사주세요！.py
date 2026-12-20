
table = [[0]*7 for i in range(11)]

n = int(input())

d = {}

for i in range(n):
    name, week,day,money = input().split()
    d[name] = [int(week),int(day),int(money)]
for i in range(n):
    name, money = input().split()
    money = int(money)
    week, day, check_money = d[name]
    if check_money <= money:
        # print(week,day)
        table[week][day] = 1

eat_days = []
temp_day = 0
for i in range(1,11):
    for j in range(7):
        if table[i][j] == 1:
            temp_day += 1
        else:
            temp_day = 0
        eat_days.append(temp_day)

max_day = max(eat_days)
print(max_day)
