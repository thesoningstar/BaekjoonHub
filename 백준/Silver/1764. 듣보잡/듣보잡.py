n ,m = map(int,input().split())


no_heard_no_see = []
yes_heard_yes_see = []
for i in range(n):
    no_heard_no_see.append(input())
for i in range(m):
    yes_heard_yes_see.append(input())

result = list(set(no_heard_no_see)&set(yes_heard_yes_see))

result.sort()

print(len(result))
for i in result:
    print(i)