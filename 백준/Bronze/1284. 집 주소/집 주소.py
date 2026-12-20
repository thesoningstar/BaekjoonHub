
while True:
    n = input()
    if n == '0':break
    total = 0
    for i in range(len(n)):
        if n[i] == "1":
            total += 2
        elif n[i] == "0":
            total += 4
        else:
            total += 3
    total += len(n)+1
    print(total)