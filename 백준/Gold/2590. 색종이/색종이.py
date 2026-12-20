lst = [0]
for i in range(6):
    num = int(input())
    lst.append(num)

# lst[5] : 5 x 5 의 개수
# lst[6] : 6 x 6 의 개수

total = 0
one_used = 0
two_used = 0

total += lst[6]
total += lst[5]
one_used += lst[5]*11

total += lst[4]
two_used += lst[4]*5

total += lst[3]//4
if lst[3] % 4 != 0:
    total += 1
    if lst[3] % 4 == 1:
        two_used += 5
        one_used += 7
    elif lst[3] % 4 == 2:
        two_used += 3
        one_used += 6
    elif lst[3] % 4 == 3:
        two_used += 1
        one_used += 5

lst[2] -= two_used
if lst[2] < 0:
    one_used += -lst[2]*4
    lst[2] = 0

total += lst[2]//9
if lst[2] % 9 != 0:
    total += 1
    one_used += (9-(lst[2]%9))*4

lst[1] -= one_used

if lst[1] < 0:
    lst[1] = 0
total += lst[1]//36
if lst[1] % 36 != 0:
    total += 1
print(total)