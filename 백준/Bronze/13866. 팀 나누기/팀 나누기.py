lst = list(map(int, input().split()))

lst = sorted(lst)
team1 = lst[0] + lst[-1]
team2 = lst[1] + lst[-2]

distance = team2 - team1

if distance < 0:
    distance = -distance

print(distance)