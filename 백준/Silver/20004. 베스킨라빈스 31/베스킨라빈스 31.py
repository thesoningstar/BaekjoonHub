a = int(input())

for i in range(1, a + 1):
    for j in range(30,-1,-(i+1)):
        if j == 0:
            print(i)