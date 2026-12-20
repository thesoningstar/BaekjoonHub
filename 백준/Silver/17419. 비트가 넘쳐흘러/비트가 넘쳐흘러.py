n = int(input())
t = input()

k = 0

for i in range(n):
    cur_n = int(t[-1-i])
    if cur_n & 1:
        k+=1


print(k)