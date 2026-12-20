def change_number(l):
    change_l = []
    for i in range(len(l)-1):
        temp = l[i] + l[i+1]
        temp %= 10
        change_l.append(temp)
    return change_l

a = input()
b = input()

number_l = []

for i in range(8):
    number_l.append(int(a[i]))
    number_l.append(int(b[i]))
# print(number_l)

while len(number_l) != 2:
    number_l = change_number(number_l)

# res = number_l[0]*10 + number_l[1]
# print(res)
print(number_l[0], number_l[1],sep = "")