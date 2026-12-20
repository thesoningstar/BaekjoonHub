l, r, a = map(int, input().split())

while a:
    if l > r:
        r += 1
    else:
        l += 1
    a -= 1

max_team_people = min(l,r)

stay_people = max_team_people * 2

print(stay_people)