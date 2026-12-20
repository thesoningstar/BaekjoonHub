n = int(input())
a_lst = list(map(int, input().split()))
b_lst = list(map(int, input().split()))

a_lst.sort()
b_lst.sort(reverse=True)

total = 0

for i in range(n):
    for j in range(n):
        if b_lst[j] == -1: continue

        if a_lst[i]> b_lst[j]:
            a_lst[i] = b_lst[j] = -1
            total += 100
            break

for i in range(n):
    for j in range(n):
        if a_lst[i] == -1 or b_lst[j] == -1: continue

        if a_lst[i] == b_lst[j]:
            a_lst[i] = b_lst[j] = -1
            total += 20
            break
for i in range(n):
    if a_lst[i] != -1:
        total += -50

print(total)