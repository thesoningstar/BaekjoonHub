t = input()


k = 10

for i in range(1,len(t)):
    if t[i] == t[i-1]:
        k+=5
    else:
        k+=10
print(k)